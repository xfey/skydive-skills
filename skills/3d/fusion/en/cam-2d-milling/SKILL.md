---
name: fusion-cam-2d-milling
title: "2D Adaptive Roughing and 2D Contour"
description: "Control radial engagement, depth layers, stock allowance and the side of a finishing contour."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["2D Adaptive Clearing", "2D Adaptive Roughing", "2D Contour"]
sources:
  - title: "Autodesk Fusion · Generate a 2D Adaptive Roughing toolpath"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/2D-ADAPTIVE-STEPS.htm"
  - title: "Autodesk Fusion · 2D Adaptive Roughing reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUIDA73542E9-ED9C-4BD9-A87D-3A0ECA8BEB41.htm"
  - title: "Autodesk Fusion · Generate a 2D Contour toolpath"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/2D-CONTOUR-STEPS.htm"
  - title: "Autodesk Fusion · 2D Contour reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUID75B6821B-DE26-4E3B-AF10-4A54131CD9E4.htm"
---

# 2D Adaptive Roughing and 2D Contour

Use **Manufacture → Milling → 2D → 2D Adaptive Roughing** for adaptive clearing of planar pockets. **2D Contour** follows a selected chain at controlled depths.

- Pick a tool, then select faces, edges or sketches in **Geometry → Pocket Selections**. Click the red arrow to reverse the region. Counterclockwise indicates an internal pocket, clockwise a boss.

- **Passes → Optimal Load** controls radial engagement. **Multiple Depths → Maximum Roughing Stepdown** limits axial depth per level. **Heights** supplies the Z boundaries.

![Pocket clearing and wall finishing](./assets/controls.svg)

- **Stock to Leave** reserves material. Radial allowance controls walls and axial allowance controls floors. Set them independently when only walls need finishing.

- For **2D Contour**, pick the finishing edge under **Contour Selection**. Set **Bottom Height** from the selected contour. Choose **Compensation Type** according to where the tool radius offset is applied.
