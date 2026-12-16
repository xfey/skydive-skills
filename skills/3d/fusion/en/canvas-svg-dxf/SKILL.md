---
name: fusion-canvas-svg-dxf
title: "Canvas calibration and SVG or DXF insertion"
description: "Scale an image from a known distance or bring vector paths and DXF layers into sketches."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Canvas", "Calibrate", "Insert SVG", "Insert DXF"]
sources:
  - title: "Autodesk Fusion · Insert canvas (image)"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-INSERT-CANVAS.htm"
  - title: "Autodesk Fusion · Calibrate canvas (image)"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-SCALE-CANVAS.htm"
  - title: "Autodesk Fusion · Add an SVG image"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-INS-SVG.htm"
  - title: "Autodesk Fusion · Insert a DXF file"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-INS-DXF.htm"
---

# Canvas calibration and SVG or DXF insertion

**Design → Insert** offers image references and editable sketch geometry. Choose a plane or planar face to locate the input.

- **Canvas** places a raster reference. Use **Display Through** to trace through a body. Turn off **Selectable** to avoid picking the image while sketching.

- In the Browser expand **Canvases**, right-click the image → **Calibrate**. Pick two image points and type their real distance. The image scales by actual distance divided by current distance.

![Scale and layer handling](./assets/controls.svg)

- **Insert SVG** brings curves into a sketch. Use the frame or **Scale**, X/Y distances and Z angle to align them. A filled graphic needs closed paths for solid extrusion.

- **Insert DXF** interprets coordinates using **Units**. Filter **DXF Layers** and choose **Single Sketch** for a shared profile or **One Sketch per Layer** for separate visibility.
