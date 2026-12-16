---
name: premiere-pro-lumetri-color-wheels
title: "Lumetri Color Wheels: Tonal Ranges and Luminance Sliders"
description: "Balance hue and luminance independently in the shadows, midtones and highlights."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: en
os: [macos, windows]
tags: ["Color Wheels & Match", "shadows", "midtones", "highlights"]
sources:
  - title: "Use color wheels for color correction in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/correct-color-using-color-wheel.html"
  - title: "Match color between shots in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/match-color-between-shots.html"
---

# Lumetri Color Wheels: Tonal Ranges and Luminance Sliders

Each wheel applies a color bias to a broad tonal range. Its adjacent slider changes brightness in that range.

1. Select a clip and open **Window > Lumetri Color > Color Wheels & Match**. Use **Shadows** for the dark end, **Midtones** for middle values and **Highlights** for the bright end.

2. Drag the center puck toward the desired hue. Direction selects color and distance controls strength. For a cast, move a short distance toward its complement.

3. Drag the vertical slider upward to brighten or downward to darken. Lower shadows and raise highlights to increase separation while keeping the wheels centered for a neutral change.

![Wheel direction and adjacent luma sliders](./assets/controls.svg)

4. Open **Window > Lumetri Scopes**. Read the Luma waveform for tonal separation and **Parade (RGB)** for channel balance. Adjacent wheel ranges overlap.

5. When using **Apply Match**, match first and refine the resulting wheels afterward. For independent manual corrections add another Lumetri instance from the fx menu.
