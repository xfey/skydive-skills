---
name: autocad-align-pairs
title: "ALIGN point pairs and optional scaling"
description: "Register geometry with one anchor, a directed span or a third plane reference."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Point Pairs", "ALIGN", "AL"]
sources:
  - title: "AutoCAD · ALIGN (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D0FA10D5-76EE-4B80-A285-43C7F39916DB.htm"
  - title: "AutoCAD for Mac · ALIGN (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-C377D6FE-683E-4007-B06C-8FBBB1308E67.htm"
---

# ALIGN point pairs and optional scaling

`ALIGN` (`AL`) is under **Home → Modify → Align** on Windows and **Modify → 3D Operations → Align** on Mac. Select the moving set and press **Enter**.

- Alternate source and destination picks. Snap S1 on the moving geometry, then D1 on the target. **Enter** here translates S1 to D1.

- Supply S2 then D2 to align the S1→S2 direction with D1→D2. Press **Enter** at the third source prompt for two-pair alignment.

![One pair / move · Two / rotate + size · Three / orient](./assets/controls.svg)

- Answer **No** to preserve size. **Yes** applies the target span divided by the source span, so both ends coincide for coplanar alignment.

- For 3D orientation give S3 and D3 off the first axis. Their sides determine the rotation about that axis. Three pairs omit the scale prompt.
