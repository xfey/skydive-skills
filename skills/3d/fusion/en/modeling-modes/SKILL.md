---
name: fusion-modeling-modes
title: "Parametric history, direct modeling and base features"
description: "Capture future edits, work directly inside a history step or remove the parametric sequence."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Capture Design History", "Direct Modeling", "Base Feature"]
sources:
  - title: "Autodesk Fusion · Switch a design to Parametric Modeling Mode"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-CAPTURE-DESIGN-HISTORY.htm"
  - title: "Autodesk Fusion · Switch a design to Direct Modeling mode"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-DO-NOT-CAPTURE-DESIGN-HISTORY.htm"
  - title: "Autodesk Fusion · Create a base feature"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-CREATE-BASE-FEATURE.htm"
  - title: "Autodesk Fusion · Adjust Design History preference for new designs"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-DESIGN-HISTORY-PREFERENCE.htm"
  - title: "Autodesk Fusion · Detect interferences and coincident faces"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-INTERFERENCE.htm"
---

# Parametric history, direct modeling and base features

Right-click the root component in the **Browser** to switch modeling modes. Parametric mode enables **Capture Design History** for the design.

- Choose **Change to Parametric Modeling Mode** to start a timeline. Existing geometry enters the timeline as base geometry. Subsequent sketches and operations get editable entries.

- **Change to Direct Modeling Mode → Delete Parametric History** retains the current shape and discards its parametric sequence. Switching back cannot recover those steps.

![What the timeline records](./assets/controls.svg)

- For a local direct edit use **Design → Solid → Create → Create Base Feature**. Edit faces or bodies inside it, then click **Finish Base Feature** to resume recording.

- Reopen that base feature to revise its geometry as a unit. For new documents set **Preferences → Design → Default Modeling Mode**.
