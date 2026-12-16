---
name: illustrator-art-brush
title: "Art Brush: stretch guides, direction and colorization"
description: "Art Brush scaling options control how one drawing fits a path and which regions retain their proportions."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Art Brush, stretch guides, Tints, colorization]
sources:
  - title: "Create brushes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-brushes.html"
  - title: "Brushes panel overview"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/brushes-panel-overview.html"
  - title: "Modify brushes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/modify-brushes.html"
---

# Art Brush: stretch guides, direction and colorization

An Art Brush maps the source once along a stroke. Use guides when the ends must keep their length as the path changes.

1. **Create.** Select vector artwork and choose `Window > Brushes` (**F5**) > **New Brush > Art Brush**. Set the **Direction** arrow to match the intended start and end of the path.
2. **Scale.** **Stretch to Fit Stroke Length** distributes stretch across the drawing. **Scale Proportionately** changes thickness with length.

![Stretch Between Guides · Black source artwork · Only the middle stretches](./assets/setup.svg)

3. **Protect the ends.** Choose **Stretch Between Guides**. Drag each dashed guide just inside an end detail. Only the interval between them absorbs the length change.
4. **Colorize.** Under **Colorization > Method**, **Tints** maps black to the stroke color and gray to lighter tints. **None** retains the source colors. Apply the brush with **B** or click its thumbnail with a path selected.
5. **Edit scope.** Double-click the brush and choose **Apply to Strokes** to update existing uses. Use **Options of Selected Object** for one stroke. `Object > Expand Appearance` breaks the brush link.

![Stroke length and tint · Shorter path · Longer path, same end dimensions](./assets/result.svg)
