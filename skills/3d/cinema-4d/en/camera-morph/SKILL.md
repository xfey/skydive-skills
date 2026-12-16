---
name: cinema-4d-camera-morph
title: "Camera rigs and Camera Morph blending"
description: "Keep source cameras editable while a separate camera interpolates between their views."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Rig", "Camera Morph", "Output camera"]
sources:
  - title: "Cinema 4D 2026 · Camera Morph"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMORPHCAM.html"
  - title: "Cinema 4D 2026 · Camera Morph · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMORPHCAM-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Target Expression"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TTARGETEXPRESSION.html"
---

# Camera rigs and Camera Morph blending

Keep source cameras editable while a separate camera interpolates between their views.

- Parent a camera to a Null at the orbit center. Offset the camera along local Z and rotate the Null to orbit. A Target tag on the camera can track a separate point of interest.

- Select the source cameras and run **⇧C → Morph Camera**. Activate the generated camera for the viewport and render. Its Camera Morph tag references the sources.

![Rig (Orbit + distance) → Camera Morph (Blend 0% → 100%) → Output camera (Active view)](./assets/controls.svg)

- In **Simple Morph** set Camera 1 and Camera 2. Animate Blend from 0% to 100%. In **Multi Morph** reorder the list to change the route through several cameras.

- Choose Linear or Soft interpolation for the path. Edit Blend Curve for timing. Under **Morph Tracks** decide whether focal length follows the sources or stays fixed.
