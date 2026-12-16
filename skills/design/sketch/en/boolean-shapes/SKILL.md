---
name: sketch-boolean-shapes
title: "Editable Boolean shapes and Flatten"
description: "Choose overlap regions, change operand order and commit combined geometry to paths."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Union", "Subtract", "Intersect", "Difference", "Flatten"]
sources:
  - title: "Boolean operations"
    url: "https://www.sketch.com/docs/designing/shapes/boolean-operations/"
  - title: "Editing shapes"
    url: "https://www.sketch.com/docs/designing/shapes/editing-shapes/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Editable Boolean shapes and Flatten

Select overlapping shapes and choose a Boolean operation in the **toolbar**. Expand the combined shape in the **Layer List** to reach each original.

- **Union** (⌥⌘U) includes the entire footprint. **Subtract** (⌥⌘S) cuts the upper shape from the lower one. Reorder the operands to reverse the cut.

- **Intersect** (⌥⌘I) keeps only overlap. For two shapes **Difference** (⌥⌘X) keeps both outer regions and removes the overlap.

![Four results with the right circle above the left](./assets/boolean-shapes.svg)

- Click an operand’s operation icon in the Layer List to change it. **Add** (⌥⌘A) collects paths without a Boolean calculation and supports open paths.

- Set **Corners** on the result for its outer edges. Double-click an expanded child to adjust that shape’s own points. **⇧⌘H** tests the result without that child.

- Use **Layer → Combine → Flatten** to bake the result into paths. Duplicate first with **⌘D** if you still need to rearrange the source shapes.
