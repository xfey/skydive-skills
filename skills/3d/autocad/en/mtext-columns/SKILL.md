---
name: autocad-mtext-columns
title: "MTEXT columns and stacked fractions"
description: "Control paragraph flow, column height and fraction separators in one text object."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Stack Properties", "MTEXT", "MT", "MTEXTCOLUMN"]
sources:
  - title: "AutoCAD · MTEXT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E6BCE05D-B9E3-4875-BBBC-29134EA6FD51.htm"
  - title: "AutoCAD · MTEXTCOLUMN (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-188C7F13-7046-436E-9F4E-6E05984456E8.htm"
  - title: "AutoCAD · Columns Menu"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-6DF5368A-5F2F-44BE-8B80-F35FFEF80204.htm"
  - title: "AutoCAD · Stack Properties Dialog Box"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-9E737D61-58ED-4FB0-8E54-1B692D925637.htm"
  - title: "AutoCAD for Mac · MTEXT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-E6BCE05D-B9E3-4875-BBBC-29134EA6FD51.htm"
---

# MTEXT columns and stacked fractions

`MTEXT` (`MT`, Mac **Draw → Text → Multiline Text**) takes two corners. The box width controls wrapping. Double-click the object to reopen the editor.

- **Text Editor → Columns → Static Columns** fixes the column count. Set width, gutter and height. Windows **Alt+Enter** inserts a column break.

- **Dynamic Columns** adds or removes columns as text flows. `MTEXTCOLUMN` defaults for new objects are 0 none, 1 automatic height or 2 manual height.

![Static / two columns · Dynamic / reflow · Stack / slash vs #](./assets/controls.svg)

- Type `1/2` for a horizontal fraction, `1#2` for a diagonal fraction or `+0.1^-0.2` for a stack without a divider. Select the expression and choose **Stack**.

- Right-click stacked text → **Stack Properties** to edit upper and lower values, style, position and relative text size. **Unstack** returns editable inline characters.
