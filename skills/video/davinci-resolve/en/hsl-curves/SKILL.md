---
name: davinci-resolve-hsl-curves
title: "Hue vs Hue, Sat, Lum and Luma vs Sat curves"
description: "Sample a range with three points, rotate hue, reshape saturation or adjust luminance by input color."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Curves", "Hue vs Hue", "Hue vs Sat", "Hue vs Lum", "Lum vs Sat"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3121–3127"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3121"
---

# Hue vs Hue, Sat, Lum and Luma vs Sat curves

The first property selects the horizontal input range. Vertical displacement changes the second property. The flat centerline is neutral.

1. On Color (**Shift+6**), open `Curves > Hue Vs Hue` and click a color in the viewer. Resolve places three points. Drag the center vertically to rotate hue, then spread the outer anchors for a wider transition.

2. `Hue Vs Sat` increases saturation above the line and reduces it below. `Hue Vs Lum` brightens or darkens that hue range. The two red ends of the hue axis wrap together.

3. `Lum Vs Sat` runs from dark to light. Anchor the midtones, then lower the left end to suppress shadow chroma or the right end to neutralize highlights.

![Selective saturation boost by hue and reduction in shadows by luminance](./assets/diagram.svg)

4. `Sat Vs Sat` targets input saturation. Lower just its right side to compress intense colors while holding neutrals. Right-click a point to remove it.

5. All hue curves on one node sample its input RGB. To sample a newly rotated hue, add a downstream serial node with **Option+S** (Windows **Alt+S**).
