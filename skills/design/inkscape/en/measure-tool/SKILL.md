---
name: inkscape-measure-tool
title: "Measure intersections and dimensions"
description: "Read distances between crossings and keep measurements as editable drawing elements."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Measure Tool", "Scale", "Intersections", "Dimensions"]
sources:
  - title: "Inkscape · Guide · The User Interface"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/interface.html"
  - title: "Inkscape · 1.4.2 source · measure-toolbar.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/toolbar/measure-toolbar.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Measure intersections and dimensions

Read distances between crossings and keep measurements as editable drawing elements.

1. Activate the **Measure Tool (M)** and drag a baseline across objects. Move either endpoint after release. Hold **Control** (**Ctrl**) for constrained angles.

2. Select units and precision in the toolbar. A scale of 200% doubles the reported distances without resizing the artwork.

![Measure intersections and dimensions · Overall length · Intersections · Dimension line](./assets/controls.svg)

3. Toggle intermediate crossings and hidden intersections to separate the full span from distances between visible contours.

4. Use the toolbar to create guides from crossings or convert the measurement into objects. Converted labels record the current values and require updating after geometry changes.
