---
name: inkscape-symbol-libraries
title: "Symbol libraries and instances"
description: "Find library symbols and turn local artwork into reusable SVG definitions."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Symbols", "Symbol set", "Current document", "Instances"]
sources:
  - title: "Inkscape · Guide · Cloning Objects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/cloning-objects.html"
  - title: "Inkscape · 1.4.2 source · symbols.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/symbols.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Symbol libraries and instances

Find library symbols and turn local artwork into reusable SVG definitions.

1. Open **Object → Symbols** with **⇧⌘Y** (**Ctrl+Shift+Y**). Choose a symbol set or search across **All symbol sets**.

2. Drag a result onto the canvas. The document stores a definition and places a reference. Multiple uses can have independent positions and sizes.

![Symbol libraries and instances · Symbol set · Shared definition · Instance size](./assets/controls.svg)

3. For a local symbol, select the artwork and choose **Current document**. Use the add button to create the definition. Group components first if they form one unit.

4. To edit just one placed use, unlink it with **⇧⌥D** (**Shift+Alt+D**). Changing a shared definition in the XML Editor affects every remaining reference.
