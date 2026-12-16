---
name: sketchup-layout-tags
title: "LayOut viewport tag and line overrides"
description: "Change visibility and printed line styles independently across views of the same model."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["LayOut", "Tag Overrides", "Dash Scale", "Line Scale"]
sources:
  - title: "LayOut · Managing Changes to SketchUp Files"
    url: "https://help.sketchup.com/en/layout/managing-model-references"
  - title: "LayOut · Working with Dashes in SketchUp Files"
    url: "https://help.sketchup.com/en/layout/styling-sketchup-linework"
  - title: "LayOut · Using Layers"
    url: "https://help.sketchup.com/en/layout/using-layers"
---

# LayOut viewport tag and line overrides

Select one viewport → **SketchUp Model → Tags**. Expand folders and click the eye beside a tag or folder. Local visibility overrides leave other viewports and the source SKP unchanged.

- Use **⌘** (Windows **Ctrl**) to select separate rows or **Shift** for a range. A disabled folder still masks visible child tags. For an absent object also check its parent inside SketchUp.

- Use **Vector** or **Hybrid** for crisp output. Click **Default** or the line preview in **Line Style** to choose a dash pattern, color and edge width for that tag.

![Scene  ·  default line style · Viewport  ·  local override](./assets/controls.svg)

- Set viewport **Line Scale** to `1.0` for direct control of individual widths. A multiplier of `2` doubles the effective weight. **Dash Scale** independently changes the pattern spacing.

- Use the Tags reset control to return to the scene’s visibility. Reset a line style to **Default** to inherit the viewport settings. A model refresh can leave local overrides in force.

- **LayOut Layers** place the viewport and annotations on the page. Hiding a sheet layer hides its whole viewport. Tags act on entities inside the viewport.
