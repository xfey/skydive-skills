---
name: davinci-resolve-extruded-title-lighting
title: "Text 3D extrusion, lighting and Renderer 3D output"
description: "Build a camera and light rig around Text 3D and render it over live video in Fusion."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Fusion, Text 3D, lighting, Renderer 3D]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Visual Effects Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fusion-Visual-Effects.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 85 · 3D Compositing Basics"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Text 3D extrusion, lighting and Renderer 3D output

**Merge 3D** combines geometry, cameras and lights. **Renderer 3D** projects the scene into an RGBA image and controls lighting independently of the 3D viewer.

1. On `Fusion` (**Shift+5**) click empty node space. Use **Shift+Space** to add `Text 3D`. Enter a short word. In `Extrusion` try **0.08** depth and **0.01** bevel depth. Feed the text into `Merge 3D`.
2. Connect `Camera 3D` and `Directional Light` as separate inputs to the same Merge 3D. Move the camera to **Z = 3** facing the origin. Rotate the light about **30°** on Y to reveal side faces.

![Camera, light and extruded letters in a top view](./assets/rig.svg)

3. Connect `Merge 3D` to `Renderer 3D`. Choose the scene camera and check `Enable Lighting`. Press **2** on the renderer. Adjust camera Z until the full word fits.
4. Feed the renderer into a 2D `Merge` green input, `MediaIn1` into yellow, and Merge into `MediaOut1`. If one side is black add a low-intensity `Ambient Light` to Merge 3D.
5. On Text 3D’s `Transform` tab keyframe Y rotation at **−25°** on frame 0 and **0°** on frame 24. Watch the rendered output while adjusting the bevel highlight.

![Renderer 3D converts the scene to RGBA before the 2D merge](./assets/render.svg)
