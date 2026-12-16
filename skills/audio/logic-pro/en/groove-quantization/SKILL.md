---
name: logic-pro-groove-quantization
title: "Groove tracks and region quantize ranges"
description: "Derive timing from another performance and restrict correction by distance from the grid."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Groove Track", "Groove Template", "Q-Range", "Q-Flam"]
sources:
  - title: "Apple · Logic Pro · Control timing with the groove track"
    url: "https://support.apple.com/guide/logicpro/control-timing-with-the-groove-track-lgcp9a69ce11/mac"
  - title: "Apple · Logic Pro · Create groove templates"
    url: "https://support.apple.com/guide/logicpro/create-groove-templates-lgcp3fe6a76e/mac"
  - title: "Apple · Logic Pro · Advanced quantization parameters"
    url: "https://support.apple.com/guide/logicpro/advanced-quantization-parameters-lgcp35029a2b/mac"
---

# Groove tracks and region quantize ranges

A groove track supplies timing to checked tracks. A groove template is a named grid you can apply per region.

1. Control-click a track header, open `Configure Track Header` and show `Groove Track`. Click the star position on the reference track and check the tracks that should follow.

2. For a reusable grid select a source region. In `Region inspector > Quantize` choose `Make Groove Template`. Keep the source region in the project.

3. Choose that template under `Quantize` on the destination MIDI region. Expand `More`. `Q-Velocity` at 0% retains its dynamics and 100% copies the MIDI template’s velocities.

![Which notes move at ±20 ticks?](./assets/diagram.svg)

4. `Q-Range` at +20 ticks corrects only notes farther than 20 ticks from the grid. −20 limits correction to those inside the window. Zero includes all notes.

5. `Q-Strength` sets the fraction of the distance moved. `Q-Flam` spreads simultaneous notes from low to high for positive values or high to low for negative values.
