---
name: fusion-emboss
title: "Emboss and Deboss on curved faces"
description: "Wrap sketch regions onto a face and control alignment, normal direction and relief depth."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Emboss", "Deboss", "Tangent Chain"]
sources:
  - title: "Autodesk Fusion · Emboss a solid body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-EMBOSS.htm"
  - title: "Autodesk Fusion · Emboss reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-EMBOSS.htm"
---

# Emboss and Deboss on curved faces

Choose **Design → Solid → Create → Emboss** for relief that follows a curved face, such as a cylinder.

- Pick the filled **Sketch Profiles**. Select separate regions around inner loops to keep openings. Activate **Faces** and select the receiving surface.

- **Tangent Chain** extends the selection to tangentially connected faces. Disable it to limit the set to manually selected faces.

![Relief measured from the face](./assets/controls.svg)

- Use **Horizontal Distance**, **Vertical Distance** and **Rotation Angle** to position the wrap. Flip the profile normal if the relief maps to the opposite side.

- Positive **Depth** adds material with **Emboss**. Negative depth removes it with **Deboss**. Reduce depth when the offset walls of narrow regions intersect.
