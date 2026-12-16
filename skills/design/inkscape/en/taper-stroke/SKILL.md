---
name: inkscape-taper-stroke
title: "Taper stroke endpoints"
description: "Shape the two ends of an open path independently of its main width."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Taper stroke", "Start offset", "End offset", "Smoothing"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-taperstroke.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-taperstroke.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Taper stroke endpoints

Shape the two ends of an open path independently of its main width.

1. Add **Taper stroke** in **Path → Path Effects**. Choose the subpath and set stroke width for the full-width portion.

2. Use **N** to move the two taper controls. Start and end offsets determine where each transition reaches the main width.

![Taper stroke endpoints · Main width · End offset · Both ends](./assets/controls.svg)

3. Adjust start and end smoothing separately. Short transitions make abrupt points. Longer transitions distribute the width change over more of the path.

4. Set each direction to center, left or right relative to path travel. **Path → Reverse** exchanges the physical start and end.
