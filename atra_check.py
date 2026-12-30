#!/usr/bin/env python3
"""Check .atra and .atrastock files against SPEC.md and STOCK.md, version 1. Needs only Python 3.

    python3 atra_check.py look.atra film.atrastock ...

Exit code 0 when every file can be used, 1 when one cannot.
"""
import json
import math
import os
import re
import sys

MAX_BYTES = 1024 * 1024
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "atra.schema.json"), encoding="utf-8") as f:
    SCHEMA = json.load(f)["properties"]


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def check_text(data, errors):
    for key, rule in SCHEMA.items():
        if not rule or rule.get("type") != "string" or key not in data:
            continue
        if not isinstance(data[key], str):
            errors.append("%s must be text" % key)
        elif len(data[key]) > rule["maxLength"]:
            errors.append("%s is longer than %d characters" % (key, rule["maxLength"]))
    for key in ("name", "atraVersion"):
        if not data.get(key):
            errors.append("%s is missing" % key)
    if isinstance(data.get("atraVersion"), str) and not re.fullmatch(SCHEMA["atraVersion"]["pattern"], data["atraVersion"]):
        errors.append("atraVersion must look like 0.8.1")
    if isinstance(data.get("website"), str) and not data["website"].startswith("https://"):
        errors.append("website must start with https://")


def check_settings(settings, errors, warnings):
    if not isinstance(settings, dict):
        errors.append("settings must be an object")
        return
    rules = SCHEMA["settings"]["properties"]
    for name, value in settings.items():
        rule = rules.get(name)
        if rule is None:
            warnings.append("unknown setting %s is ignored" % name)
        elif "enum" in rule:
            if value not in rule["enum"]:
                errors.append("%s must be one of: %s" % (name, ", ".join(rule["enum"])))
        elif rule["type"] == "boolean":
            if not isinstance(value, bool):
                errors.append("%s must be true or false" % name)
        elif rule["type"] == "array":
            if not (isinstance(value, list) and len(value) == 3 and all(is_number(v) for v in value)):
                errors.append("%s must be three numbers" % name)
            elif not all(0 <= v <= 1 for v in value):
                warnings.append("%s is outside 0 to 1 and will be clamped" % name)
        elif not is_number(value):
            errors.append("%s must be a number" % name)
        elif not rule["minimum"] <= value <= rule["maximum"]:
            warnings.append("%s is outside %g to %g and will be clamped" % (name, rule["minimum"], rule["maximum"]))
    missing = [name for name, rule in rules.items() if name not in settings and rule["description"] != "Older settings"]
    if missing:
        warnings.append("%d settings are left out and get their defaults" % len(missing))


def check_rows(where, matrix, errors, warnings):
    if not (isinstance(matrix, list) and len(matrix) == 9 and all(is_number(v) for v in matrix)):
        errors.append("%s must be nine numbers" % where)
        return
    for row in range(3):
        off = abs(sum(matrix[row * 3:row * 3 + 3]) - 1)
        if off > 0.01:
            errors.append("%s row %d does not sum to 1" % (where, row + 1))
        elif off > 0.001:
            warnings.append("%s row %d is corrected to sum to 1" % (where, row + 1))


def check_numbers(where, value, count, low, high, errors, warnings):
    if not (isinstance(value, list) and len(value) == count and all(is_number(v) for v in value)):
        errors.append("%s must be %d numbers" % (where, count) if count > 1 else "%s must be a number" % where)
    elif not all(low <= v <= high for v in value):
        warnings.append("%s is outside %g to %g and will be clamped" % (where, low, high))


def check_part(where, part, fields, errors, warnings):
    """fields: path -> (how many numbers, lowest, highest), or None for a matrix."""
    for path, rule in fields.items():
        value = part
        for key in path.split("."):
            value = value.get(key) if isinstance(value, dict) else None
        if value is None:
            errors.append("%s.%s is missing" % (where, path))
        elif rule is None:
            check_rows("%s.%s" % (where, path), value, errors, warnings)
        else:
            check_numbers("%s.%s" % (where, path), value if rule[0] > 1 else [value], *rule, errors, warnings)


ANY = float("inf")
NEGATIVE = {"taking": None, "interimage": None, "gamma": (3, 0.2, 1.5), "balance": (3, -0.5, 0.5),
            "toe.position": (1, -4, 0), "toe.width": (1, 0.05, 2), "shoulder.position": (1, 0.5, 5), "shoulder.width": (1, 0.05, 2),
            "residualSlope": (1, 0, 0.5), "printGamma": (1, 0.5, 2), "grain.rms": (1, 0, 0.05), "grain.cloudMicrons": (1, 0.3, 10)}
PRINTS = {"neutral": {"toe.position": (1, -4, 0), "toe.width": (1, 0.05, 2), "shoulder.position": (1, 0.5, 5),
                      "shoulder.width": (1, 0.05, 2), "residualSlope": (1, 0, 0.5), "dye": None},
          "measured": dict({"crosstalk": None}, **{k: (3, -ANY, ANY) for k in
                           ("gamma", "toe", "toeWidth", "shoulder", "shoulderWidth", "dmin")})}


def check_stock(stock, errors, warnings):
    if not isinstance(stock, dict):
        errors.append("a stock must be an object")
        return
    if stock.get("version") != 1 or isinstance(stock.get("version"), bool):
        errors.append("version %r is not supported, only 1" % stock.get("version"))
    if not isinstance(stock.get("name"), str) or not stock["name"]:
        errors.append("name is missing")
    negative = stock.get("negative")
    if not isinstance(negative, dict):
        errors.append("negative is missing")
    else:
        check_part("negative", negative, NEGATIVE, errors, warnings)
        if "tint" in negative:
            check_numbers("negative.tint", negative["tint"], 3, -0.1, 0.1, errors, warnings)
        if "hue" in negative:
            check_part("negative.hue", negative["hue"], {"turn": (6, -45, 45), "saturation": (6, -0.5, 0.5)}, errors, warnings)
    if "print" in stock:
        pr = stock["print"]
        if not isinstance(pr, dict) or pr.get("model") not in ("neutral", "measured"):
            errors.append("print.model must be neutral or measured")
        else:
            check_part("print", pr, PRINTS[pr["model"]], errors, warnings)


def reject_constant(name):
    raise ValueError("%s is not a JSON number" % name)


def check(raw):
    """Errors and warnings for the bytes of one file."""
    errors, warnings = [], []
    if len(raw) > MAX_BYTES:
        return ["the file is over 1 MB"], warnings
    try:
        data = json.loads(raw.decode("utf-8"), parse_constant=reject_constant)
    except (ValueError, RecursionError) as e:
        return ["not valid JSON: %s" % e], warnings
    if isinstance(data, dict) and data.get("format") == "atra.stock":
        check_stock(data, errors, warnings)
        return errors, warnings
    if not isinstance(data, dict) or data.get("format") != "atra":
        return ["format must be atra or atra.stock"], warnings
    if data.get("version") != 1 or isinstance(data.get("version"), bool):
        return ["version %r is not supported, only 1" % data.get("version")], warnings
    for key in data:
        if key not in SCHEMA:
            warnings.append("unknown field %s is ignored" % key)
    check_text(data, errors)
    if "stock" in data:
        errors.append("a look cannot hold a stock: use an .atrastock file")
    check_settings(data.get("settings"), errors, warnings)
    return errors, warnings


def main(paths):
    if not paths:
        print(__doc__.strip())
        return 1
    bad = False
    for path in paths:
        try:
            with open(path, "rb") as f:
                errors, warnings = check(f.read(MAX_BYTES + 1))
        except OSError as e:
            errors, warnings = [str(e)], []
        print("%s: %s" % (path, "cannot be used" if errors else "OK"))
        for line in errors:
            print("  error: " + line)
        for line in warnings:
            print("  note: " + line)
        bad = bad or bool(errors)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
