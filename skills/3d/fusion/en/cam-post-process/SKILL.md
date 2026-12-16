---
name: fusion-cam-post-process
title: "NC programs, post selection and operation order"
description: "Group generated toolpaths, choose controller-specific output and preserve operation dependencies."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Post Process", "NC Program", "Post Properties"]
sources:
  - title: "Autodesk Fusion · Create an NC program"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-NC-PROGRAM-STEPS.htm"
  - title: "Autodesk Fusion · Post process a manufacturing operation"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-POST-PROCESS-OPERATIONS.htm"
  - title: "Autodesk Fusion · Select a post processor"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-REF-NC-PROGRAM-POST-SELECTION.htm"
  - title: "Autodesk Fusion · NC Program reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-REF-NC-PROGRAM.htm"
---

# NC programs, post selection and operation order

**Manufacture → Setup → Create NC Program** saves an operation group. **Actions → Post Process** opens the NC Program dialog for output.

- With generated operations in the active setup, use **Settings → Post** to select a post processor compatible with the machine and control. **Post Properties** depend on that selection.

- **Name/Number** identifies the program. **File Name** and **Output Folder** locate the emitted file. The machine program number and disk filename can differ.

![From toolpaths to NC output](./assets/controls.svg)

- **Operations** includes the active setup by default. Clear unwanted operations. **Reorder to Minimize Tool Changes** groups common tools, so keep operations ordered when one relies on earlier stock removal.

- Enable **Create in Browser** to retain the NC program and **Open NC File in Editor** to display the result. **Post** translates the selected operations into NC code.
