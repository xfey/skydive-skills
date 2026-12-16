---
name: fusion-timeline-rollback
title: "Timeline rollback, suppression and Compute All"
description: "Insert features upstream and distinguish temporary rollback from persistent suppression."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Timeline Marker", "Edit Feature", "Suppress Features", "Compute All"]
sources:
  - title: "Autodesk Fusion · Use the Timeline"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-USE-TIMELINE.htm"
  - title: "Autodesk Fusion · Compute parameters, features, and assembly relationships in a design"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-COMPUTE-ALL.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Timeline rollback, suppression and Compute All

The **Timeline** runs left to right along the bottom of a parametric design. The marker divides evaluated features from future steps.

- Drag the **Timeline Marker** left to roll back. Create a feature there to insert it ahead of the dimmed steps. **Move to End** replays the remaining history.

- Right-click an operation and choose **Edit Feature** to change its inputs. Reorder by dragging its icon, keeping referenced sketches and faces before their consumers.

![Feature evaluation order](./assets/controls.svg)

- **Suppress Features** skips selected operations and dependent features even at the end. **Unsuppress Features** restores them. Hiding a body only changes its display.

- Run **Modify → Compute All** with **⌘B** (**Ctrl+B** on Windows). For a warning, start with the earliest flagged feature and open **Review Warning** to locate broken inputs.
