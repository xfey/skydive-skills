---
name: autocad-trim-extend
title: "Trim and Extend in Quick and Standard modes"
description: "Limit cutting edges, sweep a fence and use implied intersections."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Cutting Edges", "TRIM", "TR", "EX", "EXTEND", "TRIMEXTENDMODE", "EDGEMODE"]
sources:
  - title: "AutoCAD · TRIM (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B1A185EF-07C6-4C53-A76F-05ADE11F5C32.htm"
  - title: "AutoCAD · EXTEND (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-89DD7B0F-F4F1-410D-9A3A-5847CA5F8744.htm"
  - title: "AutoCAD · TRIMEXTENDMODE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-52B3803E-FADC-4D7B-9BF2-A176C7FB7535.htm"
  - title: "AutoCAD · EDGEMODE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-ED7D2A22-0C65-49C3-A58E-D10A3BECBE57.htm"
  - title: "AutoCAD for Mac · TRIM (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-9BDDB7BC-14A3-490E-BE82-1A00182F94CC.htm"
---

# Trim and Extend in Quick and Standard modes

`TRIM` (`TR`) and `EXTEND` (`EX`) share **Home → Modify** (Mac **Modify → Trim / Extend**). Pick the portion to remove or the end to lengthen.

- **Mode → Quick** (`TRIMEXTENDMODE=1`) treats all eligible objects as boundaries. A picked object with nothing to trim can be deleted entirely.

- **Standard** (0) asks for cutting or boundary edges first. Select those edges, press **Enter**, then pick targets. An empty first **Enter** selects all edges.

![Cut side / TR · Near end / EX · Implied edge / 1](./assets/controls.svg)

- Hold **Shift** while picking to swap Trim and Extend temporarily. In Quick mode drag a freehand path or click two empty points for a fence.

- **Fence** crosses multiple targets. Run it through the portions to remove or near the ends to extend. **Undo** reverses the last change.

- **Edge → Extend** (`EDGEMODE=1`) uses the implied continuation of a boundary. **No Extend** (0) requires a real boundary there.
