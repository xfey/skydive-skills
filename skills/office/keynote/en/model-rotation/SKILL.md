---
name: keynote-model-rotation
title: "USDZ rotation and embedded 3D animation"
description: "Set precise model orientation, play embedded motion or interpolate two poses across slides."
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["USDZ", "3D Rotation", "Play in Slideshow", "Magic Move"]
sources:
  - title: "Add 3D objects in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/add-3d-objects-tane2b2f4354/mac"
  - title: "Add transitions between slides in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/add-transitions-tanff5ae749e/mac"
---

# USDZ rotation and embedded 3D animation

Set precise model orientation, play embedded motion or interpolate two poses across slides.

1. Choose `Insert Media > Choose File`, select a `.usdz`, `.usda` or `.usdc` file and click **Insert**. Drag the center Rotate control to orbit the model.

2. Open `Format > 3D Object > 3D Rotation` and enter X, Y and Z angles. **Reset Rotation** returns all three to 0°.

3. The lower-right Play button appears only for embedded animation. Enable **Play in Slideshow** to start that motion automatically.

![3D Object — USDZ · 3D Rotation — X · Y · Z · Play — Embedded animation](./assets/diagram.svg)

4. For a controlled turn, duplicate the slide with ⌘D and rotate the copy’s model. Apply `Animate > Add an Effect > Magic Move` to the first slide.

5. Other file formats and Keynote for iCloud display a 2D representation. Keep the Keynote source for editable 3D orientation.
