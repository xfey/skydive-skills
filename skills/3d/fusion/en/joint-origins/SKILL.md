---
name: fusion-joint-origins
title: "Joint origin snaps, orientation and offsets"
description: "Place reusable local joint frames from geometry and control their handed orientation."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Joint Origin", "Reorient", "Snap"]
sources:
  - title: "Autodesk Fusion · Create a joint origin"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-CREATE-JOINT-ORIGIN.htm"
  - title: "Autodesk Fusion · Joint Origin reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-DF48D1FE-01AF-473E-B1D9-C634EFC4C053.htm"
  - title: "Autodesk Fusion · Joint reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-448D0BF0-6CD8-4E2F-AF94-58BAB7F716EC.htm"
---

# Joint origin snaps, orientation and offsets

Use **Design → Assemble → Joint Origin** to store a frame on a component before pairing it with another.

- **Simple** uses a **Snap** on geometry such as a circular edge center. Hover different faces at a shared edge to change the inferred orientation.

- **Between Two Faces** places the origin midway between two planes at the chosen snap. **Two Edge Intersection** uses the crossing of two nonparallel coplanar lines.

![Origin placement modes](./assets/controls.svg)

- Enable **Reorient**. Select **Z Axis** for the main direction and **X Axis** to set rotation about it. **Flip** reverses the frame orientation.

- Enter **Offset X**, **Offset Y**, **Offset Z** in the local frame. Use **Angle** for clocking. Select the saved origin when defining a joint so the placement follows its references.
