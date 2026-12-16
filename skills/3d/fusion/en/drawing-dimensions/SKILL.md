---
name: fusion-drawing-dimensions
title: "Drawing center marks, dimensions and tolerances"
description: "Locate circular features, place associative dimensions and present allowable variation."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Center Mark", "Center Line", "Dimension", "Tolerance"]
sources:
  - title: "Autodesk Fusion · Create a center line"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-ADD-CENTERLINE.htm"
  - title: "Autodesk Fusion · Create a center mark"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/GUID-1A67B648-E351-4E59-B587-CA8C5C541BC5.htm"
  - title: "Autodesk Fusion · Create dimensions on a sheet"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-CREATE-DIMENSION.htm"
  - title: "Autodesk Fusion · Dimension reference (Drawing workspace)"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-REF-DIMENSION-DLG.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Drawing center marks, dimensions and tolerances

In **Drawing**, dimensions annotate the projected model. Edit driving geometry in Design to change the part.

- **Geometry → Center Mark** (**C**) picks a circular edge. **Center Line** uses two edges. Double-click the view to automate center marks and center lines by feature type.

- **D** starts **Dimension → Dimension**. Pick references and move the cursor to place linear, angular, radius or diameter values. Use **Aligned Dimension** for the true length of an inclined line in the view.

![Equivalent tolerance formats](./assets/controls.svg)

- Double-click a dimension and enable **Tolerance**. **Symmetrical** takes one ± value. A size of 20 ±0.10 spans 19.90 to 20.10. **Deviation** displays upper and lower deviations. **Limit** displays the two allowable sizes.

- **Fit** specifies a hole or shaft system and class. If a model edit breaks a drawing reference, use **Reassociate** from the **Annotation Monitor** warning to select replacement geometry.
