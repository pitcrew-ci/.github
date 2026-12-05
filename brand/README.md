# PitCrew brand kit: Witness Mark

This folder is the source of truth for the PitCrew brand files.
The generator in `build/` makes every SVG file and every PNG file in this folder.
Do not edit an SVG file or a PNG file by hand. Change the generator, then build again.

The idea: a mechanic paints a stripe across a tightened wheel nut. The stripe shows that a person measured the joint.
PitCrew publishes measured speed-ups with run ids. The red stripe marks each measured value.

Raw URL base: `https://raw.githubusercontent.com/pitcrew-ci/.github/main/brand/`

## Files

| File | Use |
| --- | --- |
| `logo.svg`, `logo-dark.svg` | Large logo with stencil letters. Use it at a height of 44 px or more. |
| `logo-small.svg`, `logo-small-dark.svg` | Small logo with plain letters. Use it at a height below 44 px. |
| `logo-mono.svg` | One-colour logo. It uses `currentColor`. |
| `logo-mark.svg`, `logo-mark-dark.svg` | The mark without a tile, for a light ground and for a dark ground. Use it at 48 px or more. |
| `favicon.svg` | The mark on a tile. It follows the colour scheme of the system. |
| `avatar.svg`, `avatar.png` | The mark on a square tile, 500 x 500 px. |
| `icons/*.svg` | 24 icons on a 24-unit grid, 1.5-unit stroke. Use them at 24 px or more. |
| `icons/16/*.svg` | The same 24 icons with a 2-unit stroke. Use them at 16 px. |
| `banners/banner-<repo>.svg`, `banners/banner-<repo>-dark.svg` | README banner, 1280 x 320, for each of the 7 repositories. |
| `banners/banner-org.svg`, `banners/banner-org-dark.svg` | Banner of the organization profile, 1280 x 360. |
| `social/social-<repo>.svg`, `social/social-<repo>.png` | Social preview image, 1280 x 640, for each of the 7 repositories. |
| `social/social-template.svg` | Template of the social preview image, with the safe area. |
| `social-card.svg`, `social-card.png` | Social card of the docs site, 1200 x 630. |

All text in the SVG files is paths. The files need no font and no network.

## Palette

| Name | Light | Dark | Role |
| --- | --- | --- | --- |
| Paper (light), Floor (dark) | `#F1EEE6` | `#121416` | Page ground |
| Sheet (light), Bench (dark) | `#FBFAF6` | `#1B1E21` | Cards, sidebar, tables |
| Graphite (light), Chalk (dark) | `#17191C` | `#ECE8DE` | Text, line work, buttons |
| Steel | `#5E646B` | `#9AA0A6` | Secondary text, dimensions |
| Witness Red | `#E0421C` | `#FF5A2E` | Accent: measured values, the current item |
| Witness Red as text | `#B5330F` | `#FF7A55` | Accent text |
| Layout Blue | `#1F4FA8` | `#86ABF7` | Links, notes |
| Brass | `#C99A2E` | `#E0B44A` | Cautions |
| Brass as text | `#8A6508` | `#E0B44A` | Caution text |
| Rule | `#D3CEC1` | `#343A40` | Lines, borders |

## Fonts

All fonts have the SIL Open Font License 1.1. Each folder in `build/fonts/` has the font files and its `OFL.txt`.

| Family | Weights | Use |
| --- | --- | --- |
| Big Shoulders Stencil Display | 800 | The large wordmark and the part labels only |
| Big Shoulders Display | 700, 800 | Headings, the small wordmark, numbers |
| IBM Plex Sans | 400, 600 | Text |
| IBM Plex Mono | 400, 500 | Code, labels, dimensions |

A site that uses these fonts must serve the font files itself.

## Usage rules

1. Do not put the bare mark in its light colours on a dark ground. On a dark ground, use `logo-mark-dark.svg`, `logo-dark.svg`, or the tile (`favicon.svg`, `avatar.svg`).
2. Do not put the bare mark in its dark colours on a light ground. On a light ground, use `logo-mark.svg` or `logo.svg`.
3. Give each `<picture>` element that shows a mark, a logo or a banner a dark source. See the example below.
4. Use Witness Red only for a measured value, for the current item and for the stripe of the mark.
5. Use the stencil letters only for the large logo and for the part labels.
6. Do not change the angle of the stripe, the colours of the mark or the space between the mark and the letters.
7. Each icon has one meaning. Do not use an icon for a second meaning.
8. Show a number only when a public run id supports it.

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pitcrew-ci/.github/main/brand/logo-mark-dark.svg">
  <img src="https://raw.githubusercontent.com/pitcrew-ci/.github/main/brand/logo-mark.svg" alt="PitCrew" width="64">
</picture>
```

## Contrast

The rule: only the lightness of a colour can change, and only to get WCAG AA.
WCAG AA needs 4.5:1 for text and 3:1 for large text and for graphic parts.

Colour changes for contrast: none until now. Record each change in this section.

Calculated contrast ratios of the colour pairs in the files of this folder (WCAG 2 formula):

| Pair | Light | Dark |
| --- | --- | --- |
| Graphite or Chalk on the page ground | 15.2:1 | 15.1:1 |
| Graphite or Chalk on Sheet or Bench | 16.9:1 | 13.7:1 |
| Steel on the page ground | 5.2:1 | 7.0:1 |
| Steel on Sheet or Bench | 5.7:1 | 6.3:1 |
| Witness Red on the page ground (graphic part) | 3.7:1 | 5.9:1 |
| Witness Red as text on the page ground | 5.3:1 | 7.2:1 |
| Layout Blue on the page ground | 6.6:1 | 8.1:1 |
| Brass as text on the page ground | 4.6:1 | 9.5:1 |

These values are calculated from the hex values. They are not measured on a rendered page.

## How to build

The generator needs Python 3 with fontTools and CairoSVG. The check also needs Pillow.

```sh
python3 -m pip install fonttools cairosvg pillow
python3 brand/build/build.py              # writes the files into brand/
python3 brand/build/build.py --out DIR    # writes the files into DIR
python3 brand/build/build.py --check      # compares a new build with brand/
```

`--check` builds into a temporary folder. It fails in these conditions:

- An SVG file is not equal, byte for byte, to the file in `brand/`.
- A PNG file has a different pixel size, or its pixels differ too much from the file in `brand/`. The limits are a mean channel difference of 1.0 (scale 0 to 255) and 1 % of the pixels with a channel difference above 32.
- `brand/` has an SVG file or a PNG file that the generator does not make.

The PNG compare is by pixels, because a different version of the cairo library can write different bytes.
On one computer, two builds gave the same PNG bytes.
`--no-png` skips the PNG files. Then the generator needs only fontTools.

`build/assets.py` holds the palette, the mark, the icons, the banner layouts and the repository descriptions.
`build/lib.py` changes text into paths. `build/build.py` is the command.

Before each commit, run these two commands:

```sh
python3 brand/build/build.py --check
scripts/check-public.sh
```

## Licence

The files of PitCrew in this repository have the Apache License 2.0. The fonts have the SIL Open Font License 1.1.
