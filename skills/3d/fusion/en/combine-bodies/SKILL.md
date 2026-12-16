---
name: fusion-combine-bodies
title: "Combine targets, tool bodies and Keep Tools"
description: "Set the Boolean result and retain reusable cutters independently."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Combine", "Keep Tools", "Intersect"]
sources:
  - title: "Autodesk Fusion · Combine solid bodies"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-COMBINE.htm"
  - title: "Autodesk Fusion · Combine reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-COMBINE.htm"
---

# Combine targets, tool bodies and Keep Tools

Open **Design → Solid → Modify → Combine** for an operation between existing solid bodies.

- Select one **Target Body** to receive the result and one or more **Tool Bodies** to supply the other volumes. For a cut, reversing those selections changes the survivor.

- **Join** unites touching or overlapping solids. A point or edge contact alone can yield a nonmanifold result. Provide a shared face or volume.

![Boolean result for target A and tool B](./assets/controls.svg)

- **Cut** subtracts the tool volume from the target. **Intersect** keeps overlapping material. Touching faces alone have no overlapping volume.

- Enable **Keep Tools** to reuse the original tools in another operation. Hide the retained tools in the Browser to expose a cut that they still occupy.
