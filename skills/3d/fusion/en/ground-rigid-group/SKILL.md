---
name: fusion-ground-rigid-group
title: "Ground To Parent, Pin and Rigid Group"
description: "Anchor a component in design coordinates or preserve relative positions inside a moving assembly."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Ground To Parent", "Pin", "Rigid Group"]
sources:
  - title: "Autodesk Fusion · Ground To Parent"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-GROUND-TO-PARENT.htm"
  - title: "Autodesk Fusion · Ground and unground components"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-GROUND-TO-PARENT-COMMAND.htm"
  - title: "Autodesk Fusion · Pin"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-PIN.htm"
  - title: "Autodesk Fusion · Create a rigid group of components"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-CREATE-RIGID-GROUP.htm"
---

# Ground To Parent, Pin and Rigid Group

For grounding, right-click a component in the **Browser**. Choose the frame that should remain stationary relative to it.

- **Ground To Parent** returns the child to its initial placement within its parent. Moving the parent carries the child. **Unground From Parent** releases that relationship.

- Check this state on the first child and pasted components. Creating a joint can automatically unground the first selected component while leaving the second grounded.

![Coordinate frames for fixed relationships](./assets/controls.svg)

- **Pin** locks the current placement in the top-level design frame and creates a timeline feature. Use **Unpin** to allow motion again.

- **Design → Assemble → Rigid Group** preserves positions among selected components while allowing the group to move. Use **Include Child Components** only for descendants that should move rigidly too.
