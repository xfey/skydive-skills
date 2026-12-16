---
name: final-cut-pro-custom-lut
title: "Custom LUT input, output and effect order"
description: "Insert a LUT at a deliberate point in the clip effect stack."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Custom LUT", "Mix", "effect order"]
sources:
  - title: "Apple · Apply LUTs"
    url: "https://support.apple.com/guide/final-cut-pro/apply-luts-ver24f966423/mac"
  - title: "Apple · Change clip effect order"
    url: "https://support.apple.com/guide/final-cut-pro/change-clip-effect-order-ver761c7810/mac"
  - title: "Apple · Copy effects between clips"
    url: "https://support.apple.com/guide/final-cut-pro/copy-effects-between-clips-ver3029fc422/mac"
---

# Custom LUT input, output and effect order

The Custom LUT effect processes the result of effects above it. Changing their order changes which values enter the table.

1. Open Effects (**⌘5**), search for `Custom LUT` and drag it onto the timeline clip. Open the Video inspector (**⌘4**).

2. Choose `LUT > Choose Custom LUT` and select a supported table such as a .cube file. A folder imports as a submenu.

![Processing from top to bottom · Balance / Custom LUT / Output trim / Result](./assets/diagram.svg)

3. Set `Input` and `Output` to the table’s documented spaces. For a Log conversion first check that the Info inspector’s Camera LUT has not already converted the source.

4. Drag the effect below a balancing correction and above a final trim. Reduce `Mix` for a creative look. Keep a required technical conversion at full strength.

5. Use `LUT > Reveal in Finder` to collect the table for another Mac. Send the LUT file separately with the library.
