---
name: inkscape-color-proofing
title: "ICC display profiles and soft proofing"
description: "Simulate an output device and identify colors outside its gamut."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Color Management", "ICC", "Soft proofing", "Gamut warning"]
sources:
  - title: "Inkscape · Guide · Colors"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/color.html"
  - title: "Inkscape · 1.4.2 source · inkscape-preferences.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/inkscape-preferences.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# ICC display profiles and soft proofing

Simulate an output device and identify colors outside its gamut.

1. Open **Preferences → Input/Output → Color management**. Choose a monitor profile for the display being used. Keep the output device profile separate.

2. Under **Proofing**, enable **Simulate output on screen** and choose the target device profile. Set the rendering intent used to map source colors into its gamut.

![ICC display profiles and soft proofing · Source colors · Device gamut · Gamut warning](./assets/controls.svg)

3. Enable **Mark out of gamut colors** and choose a warning color distinct from the artwork. Compare with and without black point compensation in dark areas.

4. Toggle **View → Color Management** to compare previews. The display simulation leaves SVG paint values intact and does not produce a CMYK deliverable.
