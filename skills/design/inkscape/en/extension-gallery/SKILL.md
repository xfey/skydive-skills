---
name: inkscape-extension-gallery
title: "Extension Gallery and repeat settings"
description: "Find an installed extension and reuse or revise its last parameters."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Extension Gallery", "Live preview", "Previous Extension", "Settings"]
sources:
  - title: "Inkscape · Guide · Extensions"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/extensions.html"
  - title: "Inkscape · 1.4.2 source · extensions-gallery.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/extensions-gallery.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Extension Gallery and repeat settings

Find an installed extension and reuse or revise its last parameters.

1. Open **Extensions → Extension Gallery**. Filter by category or search by name. The gallery lists available effects and their descriptions.

2. Select the required object types on the canvas and choose **Run**. An ellipsis indicates that the effect accepts additional input.

![Extension Gallery and repeat settings · Search effects · Gallery · Run again](./assets/controls.svg)

3. When available, **Live preview** redraws the result as parameters change. Apply once to commit. A typical geometry extension writes objects directly to the document.

4. Use **⌥Q** (**Alt+Q**) for **Previous Extension** with the same settings. **⇧⌥Q** (**Shift+Alt+Q**) opens **Previous Extension Settings** to revise the parameters.
