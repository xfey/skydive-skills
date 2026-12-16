---
name: fusion-cam-simulate
title: "Toolpath simulation, stock comparison and collisions"
description: "Compare simulated stock with the model and inspect verification issues at their timeline positions."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Simulate", "Verification", "Collisions"]
sources:
  - title: "Autodesk Fusion · Simulation for manufacturing"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUID76F8D8EF-2725-4203-944B-B9345936DDDB.htm"
  - title: "Autodesk Fusion · Workflow: Simulating with a machine for manufacturing operations"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-SIMULATE-OPERATIONS.htm"
  - title: "Autodesk Fusion · Workflow: Simulating without a machine for manufacturing operations"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-SIMULATE-OPERATIONS-WITHOUT-MACHINE.htm"
  - title: "Autodesk Fusion · Check for issues during simulation"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-SIMULATE-DISPLAY-ISSUES.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Toolpath simulation, stock comparison and collisions

In **Manufacture**, select a setup or operations in the Browser. Regenerate changed toolpaths with **⌘G** (Windows **Ctrl+G**).

- **Actions → Simulate** plays tool motion and material removal. For a milling setup with a linked machine model choose **Simulate with Machine** to include machine kinematics and travel limits.

- In **Display** choose **Stock → Colorization → Comparison** to locate excess or missing stock relative to the design. Use section analysis to expose internal differences.

![What simulation evaluates](./assets/controls.svg)

- Playback and verification run separately. **Skip Collision Detection for Visual Stock Simulation** can omit checks from animation while background verification still reports collisions.

- Open **Information → Issues**. Red timeline marks are errors and orange marks are warnings. Select an issue to position the simulation at the corresponding move.
