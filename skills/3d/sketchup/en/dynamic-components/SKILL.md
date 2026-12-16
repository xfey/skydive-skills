---
name: sketchup-dynamic-components
title: "Dynamic Components, options and formulas"
description: "Expose a controlled value, position repeated subcomponents and test click actions."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Dynamic Components", "Component Options", "Attributes", "Copies"]
sources:
  - title: "SketchUp · Interacting with Dynamic Components"
    url: "https://help.sketchup.com/en/sketchup/interacting-dynamic-components"
  - title: "SketchUp · Adding Attributes"
    url: "https://help.sketchup.com/en/sketchup/adding-attributes"
  - title: "SketchUp · Making Attribute Values End-User Configurable"
    url: "https://help.sketchup.com/en/sketchup/making-attribute-values-end-user-configurable"
  - title: "SketchUp · Repeating a Sub-Component Within a Dynamic Component (1 Dimension)"
    url: "https://help.sketchup.com/en/sketchup/repeating-sub-component-within-dynamic-component-1-dimension"
---

# Dynamic Components, options and formulas

Select a Dynamic Component → **Window → Component Options**. Change the controls its author exposed and click **Apply**. **Tools → Interact** runs the clicked part’s **OnClick** behavior.

- For authoring, open **Window → Component Attributes**. Expand the parent and child rows. Use **Add Attribute** on the intended row. **LenX** measures length along that component’s local red axis.

- On a nested component set **Copies** to `3`. This adds three instances to the original. Set **X** to `=COPY*LenX` to place four adjoining instances along the parent’s X direction.

![Copies = 3  ·  COPY starts at 0 · Pitch = LenX + Gap](./assets/controls.svg)

- **COPY** starts at 0. With aligned axes and a custom length **Gap** on the parent, `=COPY*(LenX+Parent!Gap)` leaves that clear distance. Copies coincide if their positions are identical.

- In attribute details choose **Users can edit as a textbox** or **Users can select from a list**. Give list entries readable labels and actual values. Apply, then test through Component Options.
