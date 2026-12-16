---
name: fusion-render-scene
title: "HDRI lighting, in-canvas previews and local rendering"
description: "Rotate environment lighting, frame the camera and choose interactive or fixed-size render output."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Scene Settings", "HDRI", "In-canvas Render", "Local Renderer"]
sources:
  - title: "Autodesk Fusion · Set the lighting, background, and camera in your render"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/GUID-5646B2CB-0156-431C-B642-BCFEBEA5722B.htm"
  - title: "Autodesk Fusion · Render in-canvas"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/GUID-C8057393-A66F-4C42-9E57-5ABF97D7EA4E.htm"
  - title: "Autodesk Fusion · Render locally"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/GUID-AFA42779-F9EB-4586-9DC2-A658646C0294.htm"
  - title: "Autodesk Fusion · Local render settings reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/RND-RENDER-LOCAL-REF.htm"
---

# HDRI lighting, in-canvas previews and local rendering

Open **Render → Setup → Scene Settings**. Select a library environment or use **Attach Custom Environment** for an HDR or EXR lighting map.

- **Brightness** controls light intensity. **Position** rotates reflections around the model. A solid-color **Background** can hide the map while retaining its lighting.

- Enable **Ground Plane** for shadows and reflections. Under **Camera**, a longer focal length narrows the field of view. **Exposure** changes image brightness.

![Scene and output controls](./assets/controls.svg)

- **In-canvas Render → In-canvas Render** refines the active view over successive iterations. Pause to compare a frame. A view change starts a new accumulation.

- For a sized image choose **Render → Render → Render With → Local Renderer**. Set custom width and height, file format and **Standard** or **Final** quality.
