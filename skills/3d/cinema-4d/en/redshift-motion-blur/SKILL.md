---
name: cinema-4d-redshift-motion-blur
title: "Motion blur steps, shutter angle and frame position"
description: "Set the exposure interval separately from the number of samples describing a curved path or deforming mesh."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Motion Blur", "Redshift", "Frame", "Movie shutter", "Transformation Steps"]
sources:
  - title: "Redshift · Motion Blur - Advanced"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Motion+Blur+-+Advanced.html"
  - title: "Redshift · Redshift Camera Object"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Redshift_Camera_Object.html"
  - title: "Cinema 4D 2026 · Particle Group · Cache"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPGROUP-SIMULATION_CACHE_GROUP.html"
---

# Motion blur steps, shutter angle and frame position

Set the exposure interval separately from the number of samples describing a curved path or deforming mesh.

- Open **⌘B** (Windows **Ctrl+B**) and enable **Redshift → Advanced → Motion Blur**. In Movie shutter mode duration in seconds equals angle ÷ 360 ÷ fps. At 24 fps, 180° exposes for 1⁄48 s.

- Choose Center for motion on both sides of the current frame. Offset shifts the interval. Check camera overrides when changing render settings has no effect.

![Frame (24 fps) → Movie shutter (180° = 1⁄48 s) → Transformation Steps (Curved motion)](./assets/controls.svg)

- Increase **Transformation Steps** for rapid rotation or curved trajectories. Two samples describe the chord between endpoints. Extra steps improve the path without lengthening exposure.

- Enable **Deformation Blur** for bending or skinning and raise Deformation Steps only where needed. It tracks vertices and costs memory. Cache simulated particles and retain velocity for changing geometry.
