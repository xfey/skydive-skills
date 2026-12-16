---
name: affinity-designer-adjustment-scope
title: "Live adjustments inside vector layers"
description: "Limit tonal changes to one object, its children or a wider layer stack."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["All below", "Nested adjustment", "Painted mask", "Adjustments"]
sources:
  - title: "Affinity Designer 2 · Using adjustment layers"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Layers/adjustmentLayers.html"
  - title: "Affinity Designer 2 · Applying adjustments"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Adjustments/adjustment_applying.html"
  - title: "Affinity Designer 2 · Layer masking"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Layers/LayerMasks.html"
---

# Live adjustments inside vector layers

Limit tonal changes to one object, its children or a wider layer stack.

1. Open **Adjustments** in the **Layers** panel or choose **Layer > New Adjustment**. With nothing selected, a top-level adjustment affects the layers below. Select a specific parent first to attach the adjustment locally.

2. Drag the adjustment onto a vector object to confine it there. For a clipped texture alone, nest the adjustment on its pixel layer. Reorder it within a group to change which lower siblings it affects.

![Live adjustments inside vector layers · All below · Nested adjustment · Painted mask](./assets/controls.svg)

3. An adjustment carries its own mask. Select its thumbnail and paint black in Pixel Persona to exclude regions, white to restore them. Lower the adjustment’s **Opacity** to weaken the whole change.

4. Double-click the adjustment in **Layers** to revise parameters. **Close** preserves the live layer. **Merge** commits the change into the layer beneath and **Delete** removes the adjustment.
