---
name: blender-camera-projection-shift
title: "Camera projection, sensor fit and lens shift"
description: "Calculate field of view, frame an orthographic image and shift composition without tilting the camera."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Camera", "Sensor Fit", "Lens Shift", "Orthographic Scale"]
sources:
  - title: "Blender 4.5 · Cameras"
    url: "https://docs.blender.org/manual/en/4.5/render/cameras.html"
  - title: "Blender 4.5 · Camera View"
    url: "https://docs.blender.org/manual/en/4.5/editors/3dview/navigate/camera_view.html"
---

# Camera projection, sensor fit and lens shift

Camera position sets perspective relationships. Focal length changes the viewing angle at a fixed position.

- Select a camera. **Ctrl+Numpad 0** sets it active and **Numpad 0** toggles camera view. Without a keypad use **F3 → Set Active Object as Camera**.

- Under **Camera Data → Lens** choose **Perspective**. With **Sensor Fit → Horizontal**, horizontal field of view = `2 × atan(sensor width / (2 × focal length))`.

- A **36 mm** sensor width and **50 mm** focal length give about **39.6°**. Horizontal fit preserves horizontal coverage when output aspect changes. Vertical fit preserves height.

![Projection rays](./assets/controls.svg)

- Level the camera to keep verticals parallel. Adjust **Shift Y** to reframe vertically and **Shift X** horizontally. Shift behaves like an off-center crop of a larger field.

- For **Orthographic** change **Orthographic Scale** to size the view. With horizontal fit and square pixels, scale 8 at 16∶9 covers 8 × 4.5 scene units. Distance still matters for clipping.
