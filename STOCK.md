# The .atrastock file format, version 1 (draft)

An `.atrastock` file holds one film stock for Atra: a camera negative and, if it has one, the print it is made for. It is a UTF-8 JSON object. Looks are `.atra` files, described in [SPEC.md](SPEC.md). A version 1 look cannot name an `.atrastock` file, so choose the stock in Atra.

This describes the file only. The film model that turns the numbers into a picture is part of the plugin and is not described here.

The file has `format` (always `atra.stock`), `version` (`1`), `name` and `negative`. `hint`, `author` and `createdWith` are optional text. Matrices are nine numbers, row by row. `print` may be left out.

## Fields

A stock must be complete. Every field below is required unless it says it may be left out. A reader refuses a stock with a missing field and never fills it in from a built-in stock.

| Field | Meaning | Valid range |
|---|---|---|
| negative.taking | how the layers see the scene, linear, row-major | rows sum to 1; det > 0.05, or three equal rows (black-and-white) |
| negative.interimage | interimage / masking in density | rows sum to 1 |
| negative.gamma | layer gamma at grey | 0.2 .. 1.5 |
| negative.balance | native colour balance, density | -0.5 .. 0.5 |
| negative.tint | the look's own cast at grey, density, + is more of that colour; always on, whatever Stock Balance. May be left out (no tint) | -0.1 .. 0.1 |
| negative.hue.turn | the look's own hues: degrees red, yellow, green, cyan, blue and magenta are turned on the film's finished light, + towards the next in that order; brightness kept, grey never moves. May be left out | -45 .. 45 |
| negative.hue.saturation | how much more (+) or less (-) saturated each of those six is rendered, as a share. May be left out | -0.5 .. 0.5 |
| negative.toe.position / width | toe, log10 exposure rel. grey | position -4 .. 0, width 0.05 .. 2 |
| negative.shoulder.position / width | shoulder | position 0.5 .. 5, width 0.05 .. 2, at least 0.5 above the toe |
| negative.residualSlope | slope kept past toe and shoulder | 0 .. 0.5 |
| negative.printGamma | contrast it is normally printed at | 0.5 .. 2 |
| negative.grain.rms | diffuse RMS granularity, 48 um, D = 1 | 0 .. 0.05 |
| negative.grain.cloudMicrons | dye-cloud sigma, microns | 0.3 .. 10 |
| print (neutral) | toe/shoulder in log10 print exposure, unwanted dye absorptions | as negative; dye rows sum to 1 |
| print (measured) | fitted per-channel curves | gamma > 0, widths > 0 |

Rows of `taking`, `interimage` and the dye matrices sum to 1. A row off by up to 0.01 is corrected with a warning. More than that is an error.

## Layout

A stock with a neutral print, from [examples/paper-boat-200.atrastock](examples/paper-boat-200.atrastock):

```json
{
  "format": "atra.stock",
  "version": 1,
  "name": "Paper Boat 200",
  "negative": {
    "taking": [0.9, 0.08, 0.02, 0.05, 0.9, 0.05, 0.02, 0.08, 0.9],
    "interimage": [1.1, -0.05, -0.05, -0.05, 1.1, -0.05, -0.05, -0.05, 1.1],
    "gamma": [0.6, 0.6, 0.6],
    "balance": [0, 0, 0],
    "toe": {"position": -1.2, "width": 0.5},
    "shoulder": {"position": 2.2, "width": 0.6},
    "residualSlope": 0.05,
    "printGamma": 1.1,
    "grain": {"rms": 0.007, "cloudMicrons": 2.5}
  },
  "print": {
    "model": "neutral",
    "toe": {"position": -2.2, "width": 0.4},
    "shoulder": {"position": 1.8, "width": 0.4},
    "residualSlope": 0.05,
    "dye": [0.9, 0.06, 0.04, 0.05, 0.9, 0.05, 0.04, 0.06, 0.9]
  }
}
```

`tint` is three numbers (red, green, blue). `hue` holds `turn` and `saturation`, six numbers each, in the order red, yellow, green, cyan, blue, magenta.

A print with `"model": "measured"` has `crosstalk` (nine numbers, rows sum to 1) and `gamma`, `toe`, `toeWidth`, `shoulder`, `shoulderWidth` and `dmin` (three numbers each: red, green, blue). It may also have a `name`.

## Rules for readers

- Refuse a `version` above 1, and ignore fields you do not know.
- Clamp numbers outside the valid range and say so.
- Never replace an installed stock with a different one that has the same name.
- A file that cannot be read must not break a render.
