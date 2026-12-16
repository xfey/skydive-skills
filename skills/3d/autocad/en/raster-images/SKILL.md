---
name: autocad-raster-images
title: "Raster attachment, clipping and frame output"
description: "Position a linked image and crop its displayed area without resampling."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Raster Image", "IMAGEATTACH", "IAT", "ICL", "IMAGECLIP", "IMAGEFRAME", "ALIGN", "FRAME"]
sources:
  - title: "AutoCAD · IMAGEATTACH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0F75E36F-6138-424C-9510-5847CE1D8852.htm"
  - title: "AutoCAD · IMAGECLIP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-9D652E1A-29F8-49BC-ABCC-37B9F1C7A1D0.htm"
  - title: "AutoCAD · IMAGEFRAME (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D736B7E4-92C8-41DF-899D-622DB58D09F3.htm"
  - title: "AutoCAD for Mac · IMAGEATTACH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0F75E36F-6138-424C-9510-5847CE1D8852.htm"
---

# Raster attachment, clipping and frame output

`IMAGEATTACH` (`IAT`) (Mac **Insert → Raster Image Reference**) selects a file and path type. Specify insertion point, scale and rotation. The host records a link.

- Use `ALIGN` with two source and destination pairs, then answer **Yes** to scale and rotate from a known distance. Pixels limit point accuracy.

- `IMAGECLIP` (`ICL`) → select frame → **New boundary** → **Rectangular** or **Polygonal**. Define the boundary in a plane parallel to the image.

![Original pixels · Polygon clip · Invert](./assets/controls.svg)

- Use **Invert Clip** to mask the inside. **Off** retains the mask and restores the full image. **Delete** removes the boundary.

- `IMAGEFRAME=2` displays an unplotted selection frame. Use 1 to print it or 0 to hide it. `FRAME` can reset this value. Include the image file with the DWG.
