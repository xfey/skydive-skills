---
name: rhino-clipping-sections
title: "Clipping depth, section styles and drawings"
description: "Scope clipping by view and object, style cut boundaries and extract section drawings."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["ClippingPlane", "ClippingSections", "Layer", "ClippingDrawings", "UpdateClippingDrawings", "Section Style", "Custom Depth"]
sources:
  - title: "McNeel · Rhino 8 · ClippingPlane"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/clippingplane.htm"
  - title: "McNeel · Rhino 8 · Section Style"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/popup_moreinformation/sectionstyle.htm"
  - title: "McNeel · Rhino 8 · Layer"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/layer.htm"
---

# Clipping depth, section styles and drawings

**View → Clipping Plane** (`_ClippingPlane`) places a clipping widget. Its triangles point toward the visible side. Resize the widget to change its on-screen extent.

- In Properties choose **Views Clipped** and **Objects Clipped** to include or exclude layers or objects. **Flip Direction** swaps sides. **Custom Depth** limits how far behind the cut remains visible.

- Use **Drafting → Sections → Create** (`_ClippingSections`) in Rhino 8. Select objects or press Enter for all. Pick direction, place successive planes, set **Name** and **SaveToNamedView** for recall.

![Clipping depth, section styles and drawings · Flip Direction / Custom Depth / Section Style](./assets/controls.svg)

- On the cut object set **Section Style → By Clipping Plane**. On the plane choose **By Layer** (`_Layer`) or **Custom**. Adjust hatch pattern, rotation and scale separately from boundary color, linetype and width scale.

- **Create Drawings** (`_ClippingDrawings`) places section and optional background geometry on World Top. Moving the plane updates dynamic drawings. After editing source geometry use **Update Drawings** (`_UpdateClippingDrawings`).
