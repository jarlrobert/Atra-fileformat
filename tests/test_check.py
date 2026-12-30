import glob
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from atra_check import SCHEMA, check  # noqa: E402

DEFAULTS = {k: v["default"] for k, v in SCHEMA["settings"]["properties"].items() if v["description"] != "Older settings"}


def run(**fields):
    data = {"format": "atra", "version": 1, "name": "Test", "atraVersion": "0.8.1", "settings": dict(DEFAULTS)}
    data.update(fields)
    return check(json.dumps({k: v for k, v in data.items() if v is not None}).encode())


class CheckTest(unittest.TestCase):
    def test_examples(self):
        paths = glob.glob(os.path.join(ROOT, "examples", "*.atra*"))
        self.assertEqual(len(paths), 3)
        for path in paths:
            with open(path, "rb") as f:
                self.assertEqual(check(f.read())[0], [], path)

    def test_refused(self):
        for fields in ({"version": 2}, {"format": "other"}, {"name": None}, {"atraVersion": None}, {"atraVersion": "new"},
                       {"settings": None}, {"stock": {}}, {"website": "http://example.com"}):
            self.assertTrue(run(**fields)[0], fields)
        for change in ({"crunch": "much"}, {"crunch": True}, {"gauge": "70mm"}, {"negStock": "V250D"}, {"printStock": "from-stock"}, {"negStock": "custom"}):
            self.assertTrue(run(settings=dict(DEFAULTS, **change))[0], change)
        self.assertTrue(check(b"{")[0])
        self.assertTrue(check(b'{"format":"atra","version":1,"name":"x","atraVersion":"0.8.1","settings":{"crunch":NaN}}')[0])
        self.assertTrue(check(b" " * (1024 * 1024 + 1))[0])

    def test_notes(self):
        self.assertEqual(run(), ([], []))
        for change in ({"crunch": 5}, {"somethingNew": 1}, {"tintColour": [2, 1, 1]}):
            errors, warnings = run(settings=dict(DEFAULTS, **change))
            self.assertEqual((errors, len(warnings)), ([], 1), change)
        self.assertEqual(run(settings={})[0], [])
        self.assertEqual(run(settings=dict(DEFAULTS, printContrast=1.2)), ([], []))

    def test_stock_must_be_complete(self):
        with open(os.path.join(ROOT, "examples", "paper-boat-200.atrastock"), encoding="utf-8") as f:
            stock = json.load(f)
        for part in ("negative", "print"):
            for key in stock[part]:
                broken = json.loads(json.dumps(stock))
                del broken[part][key]
                self.assertTrue(check(json.dumps(broken).encode())[0], (part, key))
        broken = json.loads(json.dumps(stock))
        broken["negative"]["taking"][0] = 2
        self.assertTrue(check(json.dumps(broken).encode())[0])
        broken = json.loads(json.dumps(stock))
        del broken["print"]
        self.assertEqual(check(json.dumps(broken).encode()), ([], []))


if __name__ == "__main__":
    unittest.main()
