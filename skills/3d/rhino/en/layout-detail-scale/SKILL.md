---
name: rhino-layout-detail-scale
title: "Layout detail scale, locking and layer overrides"
description: "Set paper-to-model distances and isolate layer appearance per detail."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Layout", "Detail", "Layer", "Detail Scale", "Lock", "Print Width"]
sources:
  - title: "McNeel · Rhino 8 · Layout"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/layout.htm"
  - title: "McNeel · Rhino 8 · Detail"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/detail.htm"
  - title: "McNeel · Rhino 8 · Layer"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/layer.htm"
---

# Layout detail scale, locking and layer overrides

**View → Layout → New Layout** (`_Layout`) defines a sheet. Choose paper size, orientation and initial detail count. Add frames with **Add Detail** (`_Detail`).

- Double-click inside to activate a detail and set a parallel view. Double-click outside to return to paper, then select the detail border to open **Detail View Properties**.

- In **Scale**, set 1 mm on layout equal to 50 mm in model for 1∶50. A 2 m length occupies 40 mm. Use the unit selectors when the model is in meters.

![Layout detail scale, locking and layer overrides · 1∶50 / 1∶25 / Detail On](./assets/controls.svg)

- Center the view and check **Locked** to prevent pan and zoom from changing it. Resizing the border changes the crop. Unlock to reframe.

- Activate the relevant detail and open **Layers** (`_Layer`). Leave global visibility on. Override **Detail On**, **Detail Color**, **Detail Print Color** or **Detail Print Width**. **New Detail On** sets the default for future frames.
