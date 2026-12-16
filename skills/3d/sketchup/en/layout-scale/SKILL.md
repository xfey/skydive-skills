---
name: sketchup-layout-scale
title: "LayOut viewport scene, scale and cropping"
description: "Bind a view to a named scene, set an orthographic scale and crop without resizing the drawing."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["LayOut", "Viewport", "Preserve Scale", "Clipping Mask"]
sources:
  - title: "LayOut · Selecting Scenes"
    url: "https://help.sketchup.com/en/layout/selecting-scenes"
  - title: "LayOut · Perspective and Scale"
    url: "https://help.sketchup.com/en/layout/perspective-and-scale"
  - title: "LayOut · Making a Clipping Mask"
    url: "https://help.sketchup.com/en/layout/making-clipping-mask"
---

# LayOut viewport scene, scale and cropping

Select the viewport once → **SketchUp Model → Viewport → Scene**. Choose a named SketchUp scene or right-click → **Scenes**. A named view is reproducible after editing the SKP.

- Under **Camera**, choose a standard view and enable **Ortho** for parallel projection. A perspective view has no single drawing scale because projected size changes with depth.

- Pick **Scale** or **Custom**. At 1:50 a model span of 5 m takes 100 mm on paper. For a plan, use a top view so horizontal lengths lie parallel to the sheet.

![1:50  ·  original frame · Same scale  ·  tighter frame](./assets/controls.svg)

- Enable **Preserve Scale on Resize** (also **Preserve Scale**) before dragging frame handles. The boundary changes how much is visible at the fixed scale. With it off, resizing can rescale the view.

- Double-click to enter the viewport for panning. A local camera change overrides the stored view. Use the Camera reset control to return to the scene camera, then recheck the sheet scale.

- For an irregular crop place a closed LayOut shape above the viewport. Select both → right-click → **Create Clipping Mask**. **Release Clipping Mask** restores the full frame.
