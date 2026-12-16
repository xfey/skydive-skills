---
name: photoshop-circular-badge-type
title: "Type on a path, inner and outer arcs and Baseline Shift"
description: "Place text on a closed path, move its start and end markers, flip sides and adjust the baseline."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [type on a path, badge, baseline shift, tracking]
sources:
  - title: "Add text along paths or inside shapes in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/text-typography/text-on-paths-shapes/add-text-along-paths-or-inside-shapes.html"
  - title: "Flip and move text along paths in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/text-typography/text-on-paths-shapes/flip-or-move-text-along-a-path.html"
  - title: "Adjust line and character spacing in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/text-typography/characters-glyphs/adjust-line-and-character-spacing.html"
---

# Type on a path, inner and outer arcs and Baseline Shift

Each type layer has its own start and end markers. Use separate layers for arcs that require different directions or offsets.

1. Choose **Pen (P)** or **Ellipse (U)** in **Path** mode. Close the path. Hold **Shift** while drawing an ellipse to constrain it to a circle.
2. Hover **Horizontal Type (T)** over the edge. A wavy baseline means text follows the path. A circled cursor inside the boundary creates area text. Set alignment in `Window > Paragraph`.
3. Commit the text and duplicate with **Cmd+J** (Windows **Ctrl+J**) for a second arc. With **Path Selection (A)** drag along the path to move text, or across it to flip the text to the opposite side.

![Path direction · Upper arc, Lower arc flipped, Baselines adjusted](./assets/diagram.svg)

4. In `Window > Character`, **Baseline Shift** moves glyphs perpendicular to the path. Positive values raise them relative to the baseline, negative values lower them. A flipped arc reverses the on-screen direction.
5. Drag the start or end marker with **A** to set the available arc length. If text overflows, extend the arc or reduce **Tracking**.

![Type on a path · Along path, Across path, Baseline Shift](./assets/settings.svg)
