---
name: inkscape-variable-fonts
title: "Variable fonts and OpenType features"
description: "Set continuous font axes and choose alternate glyph forms supported by the font."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Text and Font", "Variable fonts", "OpenType", "Unicode Characters"]
sources:
  - title: "Inkscape · Guide · Styling Text"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/styling-text.html"
  - title: "Inkscape · 1.4.2 source · font-variations.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/font-variations.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Variable fonts and OpenType features

Set continuous font axes and choose alternate glyph forms supported by the font.

1. Select a text range with **T** and open **Text → Text and Font** (**⇧⌘T**, **Ctrl+Shift+T**). Choose a variable font family and a starting style.

2. Adjust the axes exposed by that font. Weight **wght**, width **wdth** and optical size **opsz** have font-specific ranges. Static faces do not supply sliders.

![Variable fonts and OpenType features · Weight axis · Width axis · Ligatures](./assets/controls.svg)

3. Compare ligatures, numeral styles and other OpenType features in the preview. A feature has an effect only if the selected font implements it.

4. Apply changes and check wrapping because width and weight can change advances. Use **Text → Unicode Characters** to insert an encoded character from the chosen font.
