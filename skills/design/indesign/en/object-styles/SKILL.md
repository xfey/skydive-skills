---
name: indesign-object-styles
title: "Object styles for geometry, fitting, wrap and effects"
description: "Choose which frame attributes a reusable style controls and which remain local."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Object Styles", "Size and Position", "Frame Fitting Options", "Clear Overrides"]
sources:
  - title: "Create, import, and apply object styles"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/manage-object-styles/define-and-apply-object-styles.html"
  - title: "Remove overrides or break object style links"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/manage-object-styles/clear-object-style-overrides.html"
  - title: "Fit an object to its frame"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/manage-frames-and-objects/fit-object-to-frame.html"
  - title: "Apply opacity and transparency effects"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/advanced-color-techniques/apply-opacity-and-transparency-effects.html"
---

# Object styles for geometry, fitting, wrap and effects

An object style can standardize appearance and geometry independently. Excluded attributes keep their object-specific settings.

1. **Define.** Select a frame and choose `Window > Styles > Object Styles > New Object Style`. Choose Based On for shared defaults. Review each category’s state. Ignore leaves local values alone, while explicitly disabling a feature can remove it.

2. **Size and Position.** Define width only, height only or both. Set a reference point before assigning X or Y. Leave position ignored when the same size should apply at different page locations.

![Width only · Local heights and positions · Width and height · Shared geometry · local positions](./assets/object-styles.svg)

3. **Frame behavior.** In Frame Fitting Options set fit method, alignment and Auto-Fit. Set Text Wrap offsets on the frame. In Effects choose the target before specifying opacity or shadow.

4. **Overrides.** Apply the style to selected frames. Use Clear Overrides for differences in defined attributes. **Clear Attributes Not Defined by Style** also resets values outside that definition. Break Link to Style freezes the current settings.
