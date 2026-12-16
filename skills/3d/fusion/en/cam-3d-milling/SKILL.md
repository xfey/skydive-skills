---
name: fusion-cam-3d-milling
title: "3D Adaptive Roughing and Parallel finishing"
description: "Contain volumetric roughing, target residual stock and control finishing cusp height."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["3D Adaptive Roughing", "Rest Machining", "Parallel"]
sources:
  - title: "Autodesk Fusion · Generate a 3D Adaptive Roughing toolpath"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/3D-ADAPTIVE-STEPS.htm"
  - title: "Autodesk Fusion · 3D Adaptive Roughing reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUID09E44604-DAD8-47D6-ADC6-C100869DE724.htm"
  - title: "Autodesk Fusion · Generate a Parallel toolpath"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/3D-PARALLEL-STEPS.htm"
  - title: "Autodesk Fusion · Parallel Finishing reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUID17CC1F90-A2A5-4CC3-80EB-B7972E327E0F.htm"
---

# 3D Adaptive Roughing and Parallel finishing

Under **Manufacture → Milling → 3D**, use **3D Adaptive Roughing** for bulk removal and **Parallel** for raster passes following the model surface.

- **Geometry → Machining Boundary** restricts the area using a face, edge or sketch. Without a boundary the strategy evaluates the model within setup stock.

- For adaptive clearing set **Optimal Load** for maximum side engagement and **Maximum Roughing Stepdown** for layer depth. **Stock to Leave** reserves a finishing allowance.

![Volume removal and surface passes](./assets/controls.svg)

- **Rest Machining** confines a following tool to material remaining from earlier operations. Specify the stock source so already cleared regions can be skipped.

- In **Parallel → Passes**, 0° follows +X. Smaller **Stepover** reduces scallops. Enter **Cusp Height** to derive spacing or enable **Add Perpendicular Passes** for a second set at 90°.
