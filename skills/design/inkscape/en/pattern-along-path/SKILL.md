---
name: inkscape-pattern-along-path
title: "Pattern Along Path copy spacing"
description: "Map one path onto another with repeat, stretch and offset controls."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Pattern Along Path", "Spacing", "Normal offset", "Tangential offset"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-patternalongpath.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-patternalongpath.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Pattern Along Path copy spacing

Map one path onto another with repeat, stretch and offset controls.

1. Copy a pattern path with **⌘C** (**Ctrl+C**). Select the guide path, add **Path → Path Effects → Pattern Along Path** and paste into **Pattern source**.

2. Choose a single copy or repeats. Stretched variants adjust length to fill the guide. Use a vertical pattern setting if the source runs vertically.

![Pattern Along Path copy spacing · Pattern source · Repeated · Along path](./assets/controls.svg)

3. Set width across the path and spacing between copies. Negative spacing overlaps copies, limited to 90% of the pattern width.

4. Use tangential offset to slide the sequence along the path. Normal offset moves it sideways. Tight bends can crowd the inner edge.
