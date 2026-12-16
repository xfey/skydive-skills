---
name: qgis-layer-order-groups
title: "Layer order, visibility and mutually exclusive groups"
description: "Separate legend organization from draw order and restrict a group to one visible child."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Layers", "Mutually Exclusive Group", "Layer Order", "Add Group", "Control rendering order"]
sources:
  - title: "QGIS 3.44 · General tools"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/general_tools.html#layers-panel"
---

# Layer order, visibility and mutually exclusive groups

By default QGIS paints from the bottom of the layer tree upward. An opaque upper raster can cover vectors below.

1. Open **View → Panels → Layers**. Drag a row above another to paint it later. Clicking the row activates it for tools, while its checkbox controls visibility.

2. Use **Add Group** and drag rows under the indented branch. Clearing the group checkbox hides all descendants while retaining individual checks.

![Tree and canvas order](./assets/controls.svg)

3. To wrap existing layers at once, select their rows together and right-click **Group Selected**. Drag a child out to the parent indentation level to remove it from the group.

4. Right-click the group and enable **Mutually Exclusive Group**. Checking one child clears the other children. Nest a subgroup to switch several layers as one unit.

5. In **View → Panels → Layer Order** enable **Control rendering order**. Drag layers there to override the tree while preserving group membership. Clear the option to follow the tree again.
