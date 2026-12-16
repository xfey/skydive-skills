---
name: pixelmator-pro-tile-halftone
title: "Tile symmetry and halftone screens"
description: "Control repeat geometry, screen angle and dot definition at the output size."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Tile", "Kaleidoscope", "Halftone", "CMYK"]
sources:
  - title: "Tile effects in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-au/guide/pixelmator-pro/pixwz35vkyne/mac"
  - title: "Halftone effects in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix694yex43e/5.0/mac/27"
---

# Tile symmetry and halftone screens

1. Choose `Effects (F) > Add Effect > Tile`. **Kaleidoscope** mirrors segments. **Pinwheel** rotates copies in 90° steps. **Brickwork** offsets repeating rows.

2. Move the effect rope to select the pattern center. Adjust **Count** for Kaleidoscope reflections. Where available, Width changes segment size and Angle rotates the pattern.

3. In **Triangle Kaleidoscope**, Size controls triangle dimensions and Decay changes edge definition and vignetting.

![Reflections / Dot screen / Angled lines](./assets/diagram.svg)

4. Choose `Add Effect > Halftone` for printed screens. Use Dot Screen for points, Line Screen for parallel lines or Hatched Screen for crossing lines.

5. Increase Width for coarser marks and Sharpness for harder edges. Rotate Angle or move the effect rope to change registration. Judge at actual output size for moiré.

6. **CMYK Halftone** simulates a print pattern. Gray Component Replacement affects neutral mixtures and Under Color Removal changes near-blacks. Set the output profile separately at export.
