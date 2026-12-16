---
name: fusion-joint-types
title: "Joint and As-Built Joint degrees of freedom"
description: "Align components or preserve their placement, then select one of seven motion types."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Joint", "As-Built Joint", "Degrees of Freedom"]
sources:
  - title: "Autodesk Fusion · Joint types"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-8818AE31-958A-4A59-989B-9875A174C67A.htm"
  - title: "Autodesk Fusion · Create a joint"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-CREATE-JOINT.htm"
  - title: "Autodesk Fusion · Create an as-built joint"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-CREATE-AS-BUILT-JOINT.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Joint and As-Built Joint degrees of freedom

In **Design → Assemble**, **Joint** (**J**) aligns two joint origins. **As-Built Joint** (**⇧J**, Windows **Shift+J**) retains the existing placement.

- For **Joint**, pick the moving component first, then its counterpart. For **As-Built Joint**, select both positioned components and locate the motion origin for a nonrigid type.

- **Rigid** removes all relative motion. **Revolute** permits one rotation. **Slider** permits one translation. The diagram uses example local axes, with T for translation and R for rotation.

![Joint degrees of freedom](./assets/controls.svg)

- **Cylindrical** combines rotation and translation on the same axis. **Pin-Slot** uses different axes. Neither couples travel to rotation automatically.

- **Planar** allows two in-plane translations and rotation about the normal. **Ball** keeps the center coincident with three rotations. Preview the selected motion axes before accepting.
