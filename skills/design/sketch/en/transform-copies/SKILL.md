---
name: sketch-transform-copies
title: "Transform handles and Rotate Copies"
description: "Skew paired corners, isolate one vertex and arrange editable copies around a movable pivot."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Transform", "skew", "Rotate Copies", "rotation"]
sources:
  - title: "Editing shapes"
    url: "https://www.sketch.com/docs/designing/shapes/editing-shapes/"
  - title: "Rotating Copies"
    url: "https://www.sketch.com/docs/designing/layer-basics/rotating-copies/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
  - title: "Athens (2025.1)"
    url: "https://www.sketch.com/changelog/athens/"
---

# Transform handles and Rotate Copies

Select shapes and choose **Layer → Transform → Transform** (⌃⌘T). Athens (2025.1) changed this binding. If a guide lists ⇧⌘T, check the shortcut shown beside Transform.

- Drag a midpoint to move both adjoining corners together. Drag a corner to move its counterpart in the opposite direction along the drag axis.

- Hold **⌘** while dragging a corner to move only that corner. This keeps the other three corners in place.

![Paired edge motion, a single corner change and radial copies](./assets/transform-copies.svg)

- For rigid rotation use **⌃⌘R** and drag outside the selection. Hold **⇧** for 15° increments. **Layer → Combine → Flatten** bakes a shape’s rotation back to 0°.

- To repeat around a pivot, select a layer and choose **Layer → Path → Rotate Copies**. Enter the copy count and click **Rotate**. Text stays editable.

- Drag the central handle to relocate the pivot. Increasing the source-to-pivot distance widens the ring. Press **Return** or **Esc** to finish.
