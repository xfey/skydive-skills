---
name: fusion-cam-drilling
title: "Drill selection, bottom depth and peck cycles"
description: "Group matching holes, set full-diameter breakthrough and choose chip-breaking or retracting cycles."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Drill", "Bottom Height", "Cycle Type"]
sources:
  - title: "Autodesk Fusion · Generate a Drill toolpath"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/LP-STEP-IRONSTRATEGY_DRILL.htm"
  - title: "Autodesk Fusion · Drill reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-REF-DRILL-CMD.htm"
  - title: "Autodesk Fusion · Drilling Cycles reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-REF-DRILLING-CYCLES.htm"
---

# Drill selection, bottom depth and peck cycles

Use **Manufacture → Milling → Drilling → Drill**. Select a tool, then pick cylindrical faces, circular edges or sketch positions.

- **Select Same Diameter** expands the hole set. **Order by Depth** groups matching depths. Review direction separately for through holes accessible from both sides.

- Selecting faces lets Fusion infer **Hole Bottom**. For an edge or sketch set **Heights → Bottom Height** explicitly. The selected rim alone does not define depth.

![Depth versus retract motion](./assets/controls.svg)

- **Drill Tip Through Bottom** extends a pointed drill until the full diameter reaches the bottom plane. Include this extra tip travel when reading the simulated depth.

- Under **Cycle → Cycle Type**, ordinary drilling feeds continuously. Chip breaking makes short retracts. Deep drilling withdraws between pecks for chip evacuation. The post determines cycle output.
