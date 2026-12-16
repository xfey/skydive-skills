---
name: affinity-designer-selection-refine
title: "Selection Brush and edge refinement"
description: "Separate a pixel region and output a mask with controlled edge softness."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Selection Brush", "Refine Edges", "Mask", "Matte"]
sources:
  - title: "Affinity Designer 2 · Selection Brush Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_selectionBrush.html"
  - title: "Affinity Designer 2 · Refining pixel selection edges"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Selections/selections_refine.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Selection Brush and edge refinement

Separate a pixel region and output a mask with controlled edge softness.

1. In **Pixel Persona**, use **Selection Brush Tool (W)** on the pixel layer. Choose **Add** or **Subtract** and reduce **Width** for narrow areas. **All layers** includes other layers in the selection calculation.

2. Enable **Snap to edges** to grow toward boundaries. Click **Refine** or use **Select > Refine Edges**. Keep **Matte Edges** for image contours or turn it off for straight edges.

![Selection Brush and edge refinement · Selection Brush · Refine Edges · Mask](./assets/controls.svg)

3. Adjust **Border width** and brush uncertain areas with **Adjustment brush > Matte**. Mark definite regions with **Foreground** or **Background**. **Smooth** simplifies the contour and **Feather** softens alpha.

4. Use **Ramp** to shift partially transparent edges inward or outward. Set **Output** to **Mask** for the current target or **New Layer With Mask** for a separate masked result, then **Apply**.
