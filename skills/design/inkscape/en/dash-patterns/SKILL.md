---
name: inkscape-dash-patterns
title: "Dash sequences, phase and scaling"
description: "Control the repeating lengths and starting position of a dashed stroke."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Dashes", "Dash offset", "Custom", "Round cap"]
sources:
  - title: "Inkscape · Guide · Strokes"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/strokes.html"
  - title: "Inkscape · 1.4.2 source · dash-selector.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/dash-selector.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Dash sequences, phase and scaling

Control the repeating lengths and starting position of a dashed stroke.

1. Choose **Object → Fill and Stroke → Stroke style → Dashes**. Select a preset or **Custom** to enter alternating painted and blank lengths.

2. A sequence of **4 2 1 2** repeats a long dash, gap, short dash and gap every nine pattern units. An odd list repeats twice before the phase returns.

![Dash sequences, phase and scaling · Dash and gap · Offset · Round caps](./assets/controls.svg)

3. Change dash offset to slide the pattern along the path without moving nodes. Reversing the path changes the end used as its origin.

4. Round caps extend into each gap by half the stroke width on either side. Use flat ends for exact visible lengths and check dash scaling when changing width.
