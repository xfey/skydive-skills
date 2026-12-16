---
name: kicad-pin-helpers
title: "Pin helpers, label conversion and swapping"
description: "Break out selected pins in parallel and rearrange labels without redrawing wires."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Pin Helpers", "Change To", "Swap", "Net Label"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Pin helpers"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#pin_helpers"
  - title: "KiCad 9.0 · Schematic Editor · Converting between object types"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#change-to"
  - title: "KiCad 9.0 · Schematic Editor · Swapping objects"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#swapping_objects"
---

# Pin helpers, label conversion and swapping

In the Schematic Editor select individual symbol or sheet pins, then right-click **Pin Helpers**. If the parent symbol is selected instead, disable pin-click symbol selection in Editing Options.

- **Wire** starts a wire at every selected pin. Move the cursor to set the shared breakout length. **No Connect** marks the selected pins as intentionally open.

- **Net Label** creates names from pin names. Choosing global labels makes matching names connect project-wide. Check for repeated pin names before placing them.

![Select pins · Parallel wires · Swap labels](./assets/controls.svg)

- **Change To** in the context menu converts a selected label to another scope. Convert plain text to a label and attach its anchor to make it electrical.

- **⌥S** (**Alt+S** on Windows/Linux) swaps positions and orientations of two selected items in 9.0. Swapping labels can change connectivity. Highlight the nets afterward.
