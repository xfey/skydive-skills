---
name: inkscape-clone-original
title: "Clone original geometry and properties"
description: "Reuse selected source data while keeping a separate downstream effect stack."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Clone original", "Linked Item", "CSS Properties", "Attributes"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-clone-original.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-clone-original.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Clone original geometry and properties

Reuse selected source data while keeping a separate downstream effect stack.

1. Copy the source with **⌘C** (**Ctrl+C**). Select a receiving path and add **Clone original** from **Path → Path Effects**. Link the clipboard item under **Linked Item**.

2. Choose the shape with or without its Live Path Effects. **No Shape** permits property copying without replacing the receiver’s own outline.

![Clone original geometry and properties · Source shape · Linked item · Local effect](./assets/controls.svg)

3. Enter comma-separated attribute names or CSS properties such as fill and stroke. Leave a property out to keep local control.

4. Enable **Allow Transforms** for independent placement. Put further effects after the clone row so they operate on the linked shape.
