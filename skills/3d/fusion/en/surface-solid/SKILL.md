---
name: fusion-surface-solid
title: "Stitch, Unstitch, Thicken and Replace Face"
description: "Close a surface envelope, add material to an open sheet or reshape an existing solid boundary."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Stitch", "Unstitch", "Thicken", "Replace Face"]
sources:
  - title: "Autodesk Fusion · Stitch surface bodies"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-STITCH.htm"
  - title: "Autodesk Fusion · Unstitch faces"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-UNSTITCH.htm"
  - title: "Autodesk Fusion · Thicken a surface"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-471827A2-EDAE-411B-A1F5-C87B54615D53.htm"
  - title: "Autodesk Fusion · Replace a face"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-CA081251-AA0B-46DC-BD14-D95886B4B0F8.htm"
---

# Stitch, Unstitch, Thicken and Replace Face

**Surface → Modify → Stitch** merges neighboring sheets. A watertight shell becomes a solid automatically.

- Select the surface bodies. Green edges lie within **Tolerance**. Expand **Unstitched Edges** to locate gaps. Extend, trim or patch gaps too large for the intended tolerance.

- **Surface → Modify → Unstitch** separates selected faces. Opening a closed solid this way leaves surfaces that can be reworked and stitched again.

![From surfaces to solids](./assets/controls.svg)

- **Solid → Create → Thicken** offsets a sheet and closes its perimeter. Set **Thickness**, choose **One Side** or **Symmetric**, then choose a body operation.

- **Solid → Modify → Replace Face** extends or trims the solid to a target surface. Pick source faces first. The target must span the entire area to replace.
