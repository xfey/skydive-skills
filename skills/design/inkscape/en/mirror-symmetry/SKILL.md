---
name: inkscape-mirror-symmetry
title: "Mirror symmetry and fused seams"
description: "Edit one side while keeping the reflected geometry live."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Mirror symmetry", "Mirror line", "Fuse paths", "Split elements"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-mirror_symmetry.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-mirror_symmetry.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Mirror symmetry and fused seams

Edit one side while keeping the reflected geometry live.

1. Add **Mirror symmetry** under **Path → Path Effects**. Choose a page center axis or a freely defined mirror line.

2. With **N**, drag an endpoint to tilt the axis or its midpoint to translate it without changing the angle.

![Mirror symmetry and fused seams · Mirror axis · Reflection · Fused seam](./assets/controls.svg)

3. Enable **Fuse paths** to join across the axis. **Fuse opposite sides** chooses the other half as input. Inspect crossings where the source meets the line.

4. **Split elements** allows independent styling when style linking is off. **Discard original path** leaves only the reflection in the result.
