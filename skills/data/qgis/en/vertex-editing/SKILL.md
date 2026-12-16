---
name: qgis-vertex-editing
title: "Vertex Tool scope, shared vertices and edit buffers"
description: "Move, insert or remove vertices while keeping coincident boundaries connected."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Move", "Insert", "Topological Editing", "Toggle Editing", "Vertex Tool"]
sources:
  - title: "QGIS 3.44 · Editing vector features"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/editing_geometry_attributes.html#vertex-tool"
---

# Vertex Tool scope, shared vertices and edit buffers

Vertex edits accumulate in a layer edit buffer until saved or discarded.

1. Activate a writable layer and choose **Layer → Toggle Editing**. In the digitizing toolbar choose **Vertex Tool (Current Layer)** to restrict picking or **Vertex Tool (All Layers)** to reach other editable layers.

2. Click a vertex, move the pointer and click its destination. Click a segment to move both ends. **Shift**-double-click an edge to insert a vertex there, or click its virtual midpoint and place it elsewhere.

![Vertex operations](./assets/controls.svg)

3. Right-click a feature to bind the **Vertex Editor** to it. Select a row to highlight the vertex and edit its X, Y or available Z and M values numerically.

4. Drag a rectangle around vertices and press **Delete** to remove them. Enable **Topological Editing** on the snapping toolbar before moving a shared boundary to update coincident editable neighbors.

5. **⌘Z** (**Ctrl+Z**) reverses an unsaved change. **Layer → Save Layer Edits** commits the buffer while editing remains active. Toggle editing off to finish.
