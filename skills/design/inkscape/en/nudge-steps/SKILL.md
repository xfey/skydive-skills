---
name: inkscape-nudge-steps
title: "Nudge steps and screen pixels"
description: "Switch between fixed drawing increments and zoom-dependent positioning."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Selector Tool", "Steps", "Nudge", "Screen pixels"]
sources:
  - title: "Inkscape · Guide · The Selector Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/selector-tool.html"
  - title: "Inkscape · 1.4.2 source · select-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/select-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Nudge steps and screen pixels

Switch between fixed drawing increments and zoom-dependent positioning.

1. Select an object with **S** and press an arrow to move it by the configured amount, initially 2 px. **Shift+Arrow** moves ten increments.

2. **⌥+Arrow** (**Alt+Arrow**) moves by one screen pixel. At 400% zoom this corresponds to a quarter of a drawing pixel at nominal scale.

![Nudge steps and screen pixels · Document units · Screen pixels · Nudge distance](./assets/controls.svg)

3. Add **Shift** to move ten screen pixels. Zoom in to reduce the document distance covered by each such step.

4. Set **Preferences → Behavior → Steps → Arrow keys move by** for a different fixed increment. The same page controls rotation snaps and inset/outset steps.
