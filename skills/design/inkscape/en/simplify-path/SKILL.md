---
name: inkscape-simplify-path
title: "Simplification threshold and live fitting"
description: "Reduce dense nodes while retaining control over contour error."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Simplify", "Simplification threshold", "Node reduction", "LPE"]
sources:
  - title: "Inkscape · Guide · Editing Paths with the Node Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/editing-paths.html"
  - title: "Inkscape · 1.4.2 source · lpe-simplify.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-simplify.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Simplification threshold and live fitting

Reduce dense nodes while retaining control over contour error.

1. Select a path and use **Path → Simplify** (**⌘L**, **Ctrl+L**). The command fits fewer nodes to the contour and may soften tight corners.

2. Rapid repetitions increase simplification strength. Pause between presses to return to the base threshold, or undo an excessive pass.

![Simplification threshold and live fitting · Dense input · Fewer nodes · Fitted curve](./assets/controls.svg)

3. Adjust the simplification threshold in **Preferences → Behavior**. Smaller values retain more local detail.

4. For adjustable fitting, add **Simplify** in **Path → Path Effects**. Vary the threshold there and toggle the effect to compare with the retained input.
