---
name: cinema-4d-camera-calibration
title: "Camera Calibrator and Safe Frames"
description: "Recover perspective from parallel edges in a still and compare the solution with the output gate."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Camera Calibrator", "Grid", "Pin", "Safe Frames"]
sources:
  - title: "Cinema 4D 2026 · Camera Calibrator · Image"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCAMERAMAPPING-CM_GROUP_IMAGE.html"
  - title: "Cinema 4D 2026 · Camera Calibrator · Calibrate"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCAMERAMAPPING-CM_GROUP_CALIBRATE.html"
  - title: "Cinema 4D 2026 · Viewport · Safe Frames"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DBASEDRAW-BASEDRAW_GROUP_SAFE_FRAMES.html"
---

# Camera Calibrator and Safe Frames

Recover perspective from parallel edges in a still and compare the solution with the output gate.

- Add **Camera Calibrator** to a camera with **⇧C**. In Image load the reference and match render aspect to it. Activate the camera while placing guides.

- Under **Calibrate → Add Line** align at least two lines to different edges parallel in 3D. **⇧+Click** cycles X red, Y green, Z blue and unassigned gray. Repeat for a second axis.

![Grid (Parallel families) → Pin (Known length) → Safe Frames (Render · Action · Title)](./assets/controls.svg)

- Use a Grid for perpendicular directions. Add a Pin at a known world point and assign Known Length to a measured edge. Calibration Status distinguishes solved orientation, focal length and position.

- Press **⇧V → Safe Frames** in the viewport. Render Safe outlines the output. Action Safe and Title Safe are inset guides. Tinted opacity affects the surrounding viewport only.
