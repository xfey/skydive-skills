---
name: pages-remove-background
title: "Remove Background and Instant Alpha selection"
description: "Remove connected colors, reach disconnected regions and restore over-selected edges."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Remove Background", "Instant Alpha", "Transparency"]
sources:
  - title: "Edit an image in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/edit-an-image-tan0fbbd8428/15.4/mac/1.0"
  - title: "Place objects with text in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/place-objects-with-text-tand6205cf6d/14.2/mac/1.0"
---

# Remove Background and Instant Alpha selection

Remove connected colors, reach disconnected regions and restore over-selected edges.

1. Select a bitmap and choose `Format > Image > Remove Background`. This is the current control for the color-removal task often called Instant Alpha. Pages removes the background automatically when possible.

2. Drag slowly across a remaining color. The mask expands to include similar colors as the drag grows. Release before the selection spreads into the subject.

3. ⌥-drag across a color to remove every occurrence, including isolated patches. Use a normal drag for a single connected region when the same hue occurs in the subject.

![Drag — Adjacent colors · Option-drag — All matching areas · Shift-drag — Restore detail](./assets/diagram.svg)

4. ⇧-drag across an area that lost color to add it back. **Reset** discards all changes in the control. Click **Done** to keep the cutout.

5. To flow text into transparent areas, use `Arrange > Text Wrap > Around`, choose contour **Text Fit** and adjust **Alpha**. These settings affect text clearance independently of the picture’s pixels.
