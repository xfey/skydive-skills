---
name: sketchup-camera-views
title: "Projection, standard views and field of view"
description: "Choose measurable orthographic views or set perspective with a lens length or angle."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Parallel Projection", "Perspective", "Field of View", "Zoom"]
sources:
  - title: "SketchUp · Viewing a Model"
    url: "https://help.sketchup.com/en/sketchup/viewing-model"
  - title: "SketchUp · Default Keyboard Shortcuts"
    url: "https://help.sketchup.com/en/default-keyboard-shortcuts"
---

# Projection, standard views and field of view

**Camera → Standard Views** sets direction. Combine **Top** or **Front** with **Camera → Parallel Projection** for a plan or elevation at scale.

- Parallel lines stay parallel. Only lengths parallel to the image plane retain their true projected length. **Iso** still foreshortens inclined edges.

- **Perspective** makes distant geometry appear smaller. **Two-Point Perspective** keeps verticals upright. Pan to reframe after switching. Orbit returns to ordinary perspective.

![Parallel projection · Perspective  ·  convergence](./assets/controls.svg)

- In perspective choose **Camera → Field of View** or **Zoom** (`Z`). Type `60deg` for an angle or `35mm` for focal length. A larger angle or shorter lens widens the view.

- Drag with **Shift** while Zoom is active to vary the angle. Scrolling instead moves toward or away from the pointer. **Shift+Z** frames the model.
