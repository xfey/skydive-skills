---
name: illustrator-scatter-texture
title: "Scatter Brush: random ranges, offsets and rotation reference"
description: "Scatter Brush varies size, spacing, perpendicular displacement and rotation independently along a stroke."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Scatter Brush, random, spacing, rotation]
sources:
  - title: "Create brushes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-brushes.html"
  - title: "Brushes panel overview"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/brushes-panel-overview.html"
  - title: "Modify brushes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/modify-brushes.html"
---

# Scatter Brush: random ranges, offsets and rotation reference

Fixed values repeat consistently. Random values vary between two limits for each copy of the source.

1. **Create.** Select a vector shape and choose `Window > Brushes` (**F5**) > **New Brush > Scatter Brush**. Use **Paintbrush (B)** to draw a path or apply the thumbnail to an existing stroke.
2. **Set density.** Try **Random** with **Size 45–110%** and **Spacing 60–130%**. Lower spacing packs copies closer. Keep size fixed to isolate the effect of spacing.

![Scatter Brush · size and spacing · Fixed size and spacing · Random size and spacing](./assets/setup.svg)

3. **Set Scatter.** At 0% copies follow the centerline. A range such as **−180% to +180%** distributes centers on both sides. Use limits of the same sign to favor one side.
4. **Choose Rotation Relative To.** **Page** uses a fixed axis. **Path** follows the local tangent. Random angles of **−25° to +25°** add variation around that reference.
5. **Update.** Choose **Tints** to color black artwork with the stroke color. Double-click the brush and choose **Apply to Strokes** to revise existing uses. `Object > Expand Appearance` makes the copies independent.

![Scatter across a curved stroke · On the centerline · Both sides with path-relative rotation](./assets/result.svg)
