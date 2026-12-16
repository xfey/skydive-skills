---
name: pixelmator-pro-vector-masks
title: "Vector mask paths and gradient transparency"
description: "Keep the outline scalable while changing the visible area, gradient angle and edge softness."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Vector Mask", "Gradient Mask", "Feather"]
sources:
  - title: "Add and edit vector masks in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix0dfc363fb/mac"
  - title: "Add and edit bitmap masks in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix9feaf6a04/mac"
---

# Vector mask paths and gradient transparency

1. In **Layers**, select the content layer. Click **Mask** and choose a shape, **Custom Shape**, **Draw with Pen** or **Draw with Freeform Pen**.

2. Close the outline around the area to retain. Content outside the shape becomes transparent. Select the mask thumbnail to expose its handles on the canvas.

3. Drag the handles to resize the boundary. To substitute a different outline, click **Shape** in the bottom toolbar and pick a new shape.

![Path boundary / Gradient mask / Inverted](./assets/diagram.svg)

4. Open **Adjust Mask**. Switch **Color Mask** to **Gradient Mask** for a black-to-white transition inside the path. Edit gradient style and angle to steer the fade.

5. **Feather** softens the boundary. **Density** controls masking strength. Use **Invert Mask** to reveal the exterior instead.

6. Control-clicking the mask and editing with **Refine Mask** converts it to a bitmap. Duplicate the layer first if you need the editable path later.
