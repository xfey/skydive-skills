---
name: fusion-cam-setup-wcs
title: "Milling setup, stock and WCS origin"
description: "Define the work coordinate system, distinguish model and stock datums and locate fixtures."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Setup", "Stock", "WCS", "Fixture"]
sources:
  - title: "Autodesk Fusion · Create a setup"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-CREATE-SETUP.htm"
  - title: "Autodesk Fusion · Setup tab (milling and cutting) reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-REF-SETUP-MILL.htm"
  - title: "Autodesk Fusion · Stock tab reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-REF-SETUP-STOCK.htm"
  - title: "Autodesk Fusion · Post Process tab reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-REF-SETUP-POSTPROCESS.htm"
---

# Milling setup, stock and WCS origin

In **Manufacture → Setup → New Setup**, choose **Milling**. Select the target bodies under **Model** and separate workholding geometry under **Fixture**.

- **Stock → Mode** supports a fixed or relative box or cylinder. Fixed sizes describe known stock. Relative sizes follow the model with extra side, top and bottom material.

- Under **Work Coordinate System (WCS) → Orientation**, use **Select Z axis/plane & X axis**. Pick a plane normal for Z and an edge for X. Flip Z to point away from the machined face.

![Stock and work coordinates](./assets/controls.svg)

- **Origin → Stock box point** follows the blank. **Model box point** follows the part. With top stock of 2 mm, their top origins differ by 2 mm in Z.

- **Selected point** uses an explicit datum. **Post Process → WCS Offset** chooses a work offset for the post processor. It does not move the modeled origin.
