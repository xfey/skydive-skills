---
name: autocad-dynamic-stretch
title: "Dynamic blocks with linear stretch grips"
description: "Bind a distance parameter to a stretch frame and constrain its grip values."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Linear Parameter", "BPARAMETER", "Dynamic Blocks", "BACTION", "BEDIT", "BTESTBLOCK"]
sources:
  - title: "AutoCAD · BPARAMETER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E4460179-F0FC-4AC6-85D7-35B05D018D16.htm"
  - title: "AutoCAD · BACTION (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-98CCB318-60F6-46C9-8F90-C2B8614553C4.htm"
  - title: "AutoCAD · Create a Stretchable Dynamic Block"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-4005A6BB-388A-4EC7-BF17-555F1E6C137C.htm"
  - title: "AutoCAD · About Specifying Value Sets for Dynamic Blocks"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-FF304B11-A89E-4C28-945A-8D1443D85848.htm"
  - title: "AutoCAD for Mac · About Adding Actions to Dynamic Blocks"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-62CB485F-8608-4337-9728-DF520472D839.htm"
---

# Dynamic blocks with linear stretch grips

In `BEDIT` choose **Block Authoring Palettes → Parameters → Linear** on Windows, or `BPARAMETER` → **Linear**. Mark the fixed end first, moving end second.

- Place the label. In parameter Properties give the distance a meaningful name and set **Number of Grips** to 1 for one-sided adjustment.

- `BACTION` → choose the linear parameter, **Stretch** and the moving key point as prompted. The parameter measures distance and the action changes geometry.

![Linear parameter · Stretch frame · Grip displacement](./assets/controls.svg)

- Draw the stretch frame around moving endpoints. Then select all affected geometry. Included vertices stretch, fully enclosed selected details travel together.

- Parameter **Value Set** can use a list or a minimum, maximum and increment. An action **Distance Multiplier** of 0.5 moves a secondary set half as far.

- Windows `BTESTBLOCK` tests the grip in the editor. On Mac save and close the editor, then drag the grip on an inserted reference.
