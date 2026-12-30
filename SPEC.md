# The .atra file format, version 1 (draft)

An `.atra` file holds one look for the Atra film plugin, in one file that can be shared, sold or given away. It is a UTF-8 JSON object. It can hold panel settings, a complete film stock, or both.

This is a draft. No released version of Atra reads or writes it yet.

## Layout

```json
{
  "format": "atra",
  "version": 1,
  "name": "Harbour Dusk",
  "author": "Example Author",
  "description": "Warm highlights over cool shadows, soft blacks.",
  "website": "https://example.com",
  "license": "CC0-1.0",
  "atraVersion": "0.8.1",
  "settings": { "negStock": "v250d", "crunch": 0.25 },
  "stock": { "format": "atra.stock", "version": 1, "negative": {} }
}
```

| Field | Required | Meaning |
|---|---|---|
| `format` | yes | Always `atra` |
| `version` | yes | `1` |
| `name` | yes | The name shown in Atra, 1 to 80 characters |
| `atraVersion` | yes | The version of Atra the look was saved with, such as `0.8.1` |
| `author` | no | Who made it, up to 120 characters |
| `description` | no | Up to 1000 characters |
| `website` | no | An `https://` address, up to 300 characters |
| `license` | no | The terms for this look: an SPDX identifier or plain words, up to 300 characters |
| `createdWith` | no | The program that wrote it, up to 120 characters |
| `settings` | one of the two | Panel settings, by script name |
| `stock` | one of the two | A complete film stock |

## Rules for readers

- Refuse a `version` above 1 with a clear message.
- Ignore fields and settings you do not know, and say so. A later version 1 program may add some.
- Clamp settings outside the allowed range and say so. Refuse values of the wrong type.
- A setting that is left out has the default value in this document, also for the older settings. These defaults are frozen for version 1, even if the plugin changes its own. Loading a look therefore always gives the same result, whatever was set before.
- Treat the file as data. It never holds code, scripts or file paths. Show `website` as a link, and never open it without a click.
- Loading a look leaves the project setup and Film Stage as they are. A slider with keyframes gets a key at the current frame.
- Refuse files over 1 MB.
- A file that cannot be read must not change the node or break a render.

## Rules for writers

- Write every setting in the Vision, Lab, Creative and Texture tables, also those at their default. Write an older setting only when it is not at its default.
- Never write input, output, workflow, exposure, white balance, Film Stage, picked colours or the grain seed. They belong to the shot, not to the look.
- Write the slider values, never the name of a built-in Look or Split Tone preset. Presets may change between versions.
- Write numbers with up to 9 significant digits.

## Settings

### Vision

| Name | Default | Allowed |
|---|---|---|
| `filmOn` | true | true, false |
| `negStock` | v250d | `v250d`, `v500t`, `p400`, `g200`, `m400`, `e100`, `400h`, `s400`, `bw-250-pan`, `bw-200-reversal`, `bw-50-fine`, `bw-100-ortho` |
| `bwFilter` | none | `none`, `yellow`, `orange`, `red`, `green`, `blue` |
| `printStock` | cinema-a | `cinema-a`, `cinema-b`, `neutral`, `from-stock` |
| `filmStrength` | 1 | 0 to 1 |
| `stockBalance` | 0 | -1 to 1 |

### Lab

| Name | Default | Allowed |
|---|---|---|
| `labOn` | true | true, false |
| `crunch` | 0 | 0 to 1 |
| `skipBleach` | 0 | 0 to 2 |
| `soften` | 0 | 0 to 1 |
| `tintColour` | [1, 1, 1] | three numbers, 0 to 1 |
| `tintAmount` | 1 | 0 to 2 |
| `printDensity` | 0 | -12 to 12 |

### Creative

| Name | Default | Allowed |
|---|---|---|
| `creativeOn` | true | true, false |
| `levelsOn` | true | true, false |
| `levLift` | 0 | -0.1 to 0.25 |
| `levGamma` | 0 | -1 to 1 |
| `levGain` | 0 | -1.5 to 1.5 |
| `contrast` | 1 | 0.5 to 2 |
| `pivot` | 0 | -3 to 3 |
| `highlights` | 0 | -1 to 1 |
| `shadows` | 0 | -1 to 1 |
| `blackPoint` | 0 | -1 to 1 |
| `neutralBlack` | 0 | 0 to 1 |
| `subtractiveOn` | true | true, false |
| `subSat` | 1 | 0 to 2 |
| `tetraHueR` | 0 | -30 to 30 |
| `tetraSatR` | 1 | 0 to 2 |
| `tetraDenR` | 0 | -1 to 1 |
| `tetraHueY` | 0 | -30 to 30 |
| `tetraSatY` | 1 | 0 to 2 |
| `tetraDenY` | 0 | -1 to 1 |
| `tetraHueG` | 0 | -30 to 30 |
| `tetraSatG` | 1 | 0 to 2 |
| `tetraDenG` | 0 | -1 to 1 |
| `tetraHueC` | 0 | -30 to 30 |
| `tetraSatC` | 1 | 0 to 2 |
| `tetraDenC` | 0 | -1 to 1 |
| `tetraHueB` | 0 | -30 to 30 |
| `tetraSatB` | 1 | 0 to 2 |
| `tetraDenB` | 0 | -1 to 1 |
| `tetraHueM` | 0 | -30 to 30 |
| `tetraSatM` | 1 | 0 to 2 |
| `tetraDenM` | 0 | -1 to 1 |
| `tetraHueSkin` | 0 | -15 to 15 |
| `tetraSatSkin` | 1 | 0 to 2 |
| `tetraDenSkin` | 0 | -1 to 1 |
| `splitToneOn` | true | true, false |
| `toneShHue` | 200 | 0 to 360 |
| `toneShAmount` | 0 | 0 to 2 |
| `toneHiHue` | 35 | 0 to 360 |
| `toneHiAmount` | 0 | 0 to 2 |
| `toneBalance` | 0 | -1 to 1 |
| `toneBlackHue` | 240 | 0 to 360 |
| `toneBlackAmount` | 0 | 0 to 2 |

### Texture

| Name | Default | Allowed |
|---|---|---|
| `textureOn` | true | true, false |
| `gauge` | 16mm | `super-8`, `16mm`, `super-16`, `super-35` |
| `grain` | true | true, false |
| `grainRealistic` | false | true, false |
| `animateGrain` | true | true, false |
| `grainAmount` | 1 | 0 to 6 |
| `grainSize` | 1 | 0.5 to 4 |
| `grainColour` | 0.6 | 0 to 1 |
| `halation` | 0.25 | 0 to 2 |
| `halationSize` | 1 | 0.25 to 6 |
| `edgeEffect` | 1 | 0 to 2 |
| `mist` | 0 | 0 to 2 |
| `mistSize` | 1 | 0.25 to 3 |

### Older settings

These are no longer on the panel, but they still change the picture. They are optional. A reader sets every one that is left out to its default, so nothing stays behind from the node.

| Name | Default | Allowed |
|---|---|---|
| `printContrast` | 1 | 0.5 to 1.6 |
| `printFlash` | 0 | 0 to 0.25 |
| `printerR` | 0 | -12 to 12 |
| `printerG` | 0 | -12 to 12 |
| `printerB` | 0 | -12 to 12 |
| `printContrastR` | 0 | -0.5 to 0.5 |
| `printContrastG` | 0 | -0.5 to 0.5 |
| `printContrastB` | 0 | -0.5 to 0.5 |
| `flashHue` | 50 | 0 to 360 |
| `flashSat` | 0 | 0 to 1 |
| `levOffset` | 0 | -3 to 3 |
| `levLiftR` | 0 | -0.05 to 0.05 |
| `levGammaR` | 0 | -0.5 to 0.5 |
| `levGainR` | 0 | -0.5 to 0.5 |
| `levOffsetR` | 0 | -1 to 1 |
| `levLiftG` | 0 | -0.05 to 0.05 |
| `levGammaG` | 0 | -0.5 to 0.5 |
| `levGainG` | 0 | -0.5 to 0.5 |
| `levOffsetG` | 0 | -1 to 1 |
| `levLiftB` | 0 | -0.05 to 0.05 |
| `levGammaB` | 0 | -0.5 to 0.5 |
| `levGainB` | 0 | -0.5 to 0.5 |
| `levOffsetB` | 0 | -1 to 1 |

Menu values are fixed keys, not the words on the panel, so the panel can be renamed or translated. `cinema-a` and `cinema-b` are the first and second cinema print in the Print Stock menu of Atra 0.8.1, and `neutral` is Atra's own print.

A file with a `stock` uses that stock, and `negStock` is ignored. `printStock` can be `from-stock` only when `stock` has a `print`. If `stock` has a `print` and `printStock` is left out, the stock's own print is used.

## Stock

`stock` is the same object as in an `.atrastock` file, so stock files made with Atra Stock Builder can be put in unchanged. Older stock files with missing fields must be completed first. Matrices are nine numbers, row by row. `print` may be left out.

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

A project finds a stock by its file name, so the plugin saves the stock from an `.atra` file in its own Stocks folder when the look is loaded. It makes the file name from the stock's `name`, without path characters. It never replaces a different stock that has the same name, but gives the new one another name.

### Stock layout

A stock with a neutral print, from [examples/paper-boat.atra](examples/paper-boat.atra):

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

## Not in the format

- **No copy protection.** The file is readable text. Anyone who has it can copy it.
- **No LUTs.** Atra works on a film model, and a LUT cannot be turned into one.
- **No images.** Put previews next to the file.
