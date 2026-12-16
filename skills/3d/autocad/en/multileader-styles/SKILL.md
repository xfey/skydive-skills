---
name: autocad-multileader-styles
title: "Multileader styles, landings and branches"
description: "Control arrow geometry, landing gaps and multiple pointers sharing one note."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Multileader Style", "MLEADER", "MLS", "MLD", "MLE", "MLEADERSTYLE", "MLEADEREDIT"]
sources:
  - title: "AutoCAD · MLEADER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-764DA12B-1280-4D1A-8673-F9F8A136CB83.htm"
  - title: "AutoCAD · MLEADERSTYLE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-9435FC8D-7811-4C12-A9D7-7FCEF7A149A4.htm"
  - title: "AutoCAD · Modify Multileader Style Dialog Box"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-9A26BE7C-34BC-4E84-AD0B-67C320C9DD77.htm"
  - title: "AutoCAD · MLEADEREDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-9B157447-A952-42A2-AF68-98CC7B6F12FD.htm"
  - title: "AutoCAD for Mac · MLEADER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-764DA12B-1280-4D1A-8673-F9F8A136CB83.htm"
---

# Multileader styles, landings and branches

`MLEADERSTYLE` (`MLS`) opens **Multileader Style Manager**. Create or modify a style, then **Set Current** before starting `MLEADER` (Mac **Dimension → Multileader**).

- **Leader Format** selects straight or spline leaders, line properties and arrowhead type and size.

- **Leader Structure** limits points and segment angles. Enable a horizontal landing and specify its distance. Choose annotative sizing or a fixed scale.

![Arrow + landing · Shared note · Block content](./assets/controls.svg)

- **Content** selects Mtext or Block. For text choose attachment points on each side and a landing gap. For a block choose its source and scale.

- `MLEADER` (`MLD`) can start with the arrowhead, landing or content. Place the remaining points and finish the editor to create one object.

- `MLEADEREDIT` (`MLE`) → **Add leaders** attaches more arrows to the same content. **Remove leaders** takes away selected branches.
