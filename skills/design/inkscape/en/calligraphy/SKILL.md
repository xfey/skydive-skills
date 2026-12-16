---
name: inkscape-calligraphy
title: "Calligraphic nib and stroke dynamics"
description: "Tune a filled nib trace through angle, speed and input pressure."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Calligraphy Tool", "Fixation", "Thinning", "Mass"]
sources:
  - title: "Inkscape · Guide · The Calligraphy Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/calligraphy-tool.html"
  - title: "Inkscape · 1.4.2 source · calligraphic-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/calligraphic-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Calligraphic nib and stroke dynamics

Tune a filled nib trace through angle, speed and input pressure.

1. Use **Calligraphy (C)**. Choose a width unit and drag a stroke. The result is a filled outline with two edges, so changing ordinary stroke width adds a border.

2. Set the nib angle and increase **Fixation** for a stable orientation. At zero fixation the angle field has no effect.

![Calligraphic nib and stroke dynamics · Nib angle · Speed thinning · Tremor](./assets/controls.svg)

3. Positive **Thinning** narrows faster strokes. Negative values reverse the response. Enable pressure or tilt only when the input device supplies it.

4. Increase **Mass** to make the stroke lag behind the pointer. Use tremor for rough edges and wiggle for lateral wandering.
