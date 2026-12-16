---
name: qgis-label-positioning
title: "Move, rotate and pin labels with auxiliary storage"
description: "Store manual label positions per feature, release pinned labels and reset individual overrides."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Move Label", "Rotate Label", "Pin", "Auxiliary Storage"]
sources:
  - title: "QGIS 3.44 · Vector layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html#the-label-toolbar"
  - title: "QGIS 3.44 · Label settings"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/style_library/label_settings.html#placement-tab"
---

# Move, rotate and pin labels with auxiliary storage

The label toolbar can store coordinates and angles against a feature key while leaving its geometry in place.

1. Enable labels in **F7 → Labels**. On the label toolbar choose **Move Label, Diagram or Callout**. If prompted for auxiliary storage, choose a unique stable key so saved positions rejoin the correct records.

2. Click the label and click its destination. With the move tool select it again and press **Delete** to clear its stored position. The placement engine can then choose a location.

![Per-feature label overrides](./assets/controls.svg)

3. With **Rotate Label** click to pick up the label and click again to set its angle. **Delete** under this tool removes the stored rotation independently of the position.

4. With **Pin/Unpin Labels and Diagrams** click or drag to pin. Hold **Shift** to release or **⌘** (**Ctrl**) to toggle. Inspect the linked fields under **Layer Properties → Auxiliary Storage**.
