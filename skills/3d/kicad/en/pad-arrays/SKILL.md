---
name: kicad-pad-arrays
title: "Footprint arrays, pitch and pad numbering"
description: "Generate regular pad patterns with sequential or coordinate-based numbering."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Footprint Editor", "Create Array", "Pad Numbering", "Grid Array", "Circular Array"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Working with multiple pads"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#working_with_multiple_pads"
  - title: "KiCad 9.0 · PCB Editor · Arrays"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#creating-arrays"
  - title: "KiCad 9.0 · PCB Editor · Footprint wizards"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#footprint-wizards"
---

# Footprint arrays, pitch and pad numbering

In the Footprint Editor select a pad and use **Create from Selection → Create Array** on the context menu, **⌘T** (**Ctrl+T** on Windows/Linux).

- **Grid Array** uses counts and center spacing along two axes. The span of N centers at pitch p is `(N − 1) × p`.

- **Numbering** can start at the first unused number or a chosen value. Use coordinate identifiers for row and column layouts and inspect the traversal direction.

![Center pitch · Row and column · Circular spacing](./assets/controls.svg)

- **Circular Array** uses a center and angular step. For N equally spaced positions on a full ring the step is `360° / N`.

- **Footprint Wizard** on the toolbar generates a complete parametric pattern. Transfer its preview into the editor before refining the outline and saving to a library.
