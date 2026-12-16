---
name: blender-camera-track-focus
title: "Camera Track To axes, focus distance and aperture"
description: "Separate camera rotation from the focus plane and animate either target independently."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["camera", "Track To", "depth of field", "focus pull", "Empty"]
sources:
  - title: "Blender 4.5 · Cameras"
    url: "https://docs.blender.org/manual/en/4.5/render/cameras.html"
  - title: "Blender 4.5 · Track To Constraint"
    url: "https://docs.blender.org/manual/en/4.5/animation/constraints/tracking/track_to.html"
---

# Camera Track To axes, focus distance and aperture

Track To rotates the camera. Depth of Field changes sharpness without rotating it.

- In Object Mode use **Shift+A → Empty → Plain Axes** twice. Use one independent empty for aim and the other for focus.

- On the camera open `Object Constraints → Add Object Constraint → Track To`. Target the aim empty, **Track Axis −Z**, **Up Y**. Roll becomes ambiguous when the viewing direction aligns with world Z.

- In `Camera Data → Depth of Field` set **Focus Object** to the second empty. Clear it to edit **Distance** numerically.

![Two targets · −Z → Aim · Focus plane](./assets/setup-camera.svg)

- Select the focus empty. Hover **N → Item → Location** and press **I** at each depth change. Move keys apart to slow the transition.

- Focus uses axial depth. Lateral motion parallel to the sensor keeps the plane fixed while motion along camera Z shifts it.

- Under **Aperture** increase **F-Stop** from **2.8** to **5.6** for greater depth of field at a fixed focal length and distance.

![Focus pull · Frame 1 · near · Frame 32 · far](./assets/result-focus.svg)
