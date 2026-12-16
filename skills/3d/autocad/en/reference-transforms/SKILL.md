---
name: autocad-reference-transforms
title: "Scale and rotate by reference"
description: "Map a measured span or direction to a new length or bearing."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Reference", "SCALE", "SC", "RO", "ROTATE"]
sources:
  - title: "AutoCAD · SCALE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D4E17E51-5000-4AB6-8D6A-6D2AB4863C75.htm"
  - title: "AutoCAD · ROTATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-1C265537-FBAC-48D5-B448-B72E777071E5.htm"
  - title: "AutoCAD · Rotate and Scale Objects by Reference"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-D988658E-0A92-4353-B614-6C30CF6281A2.htm"
  - title: "AutoCAD for Mac · ROTATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-A28E361A-9A15-4DC6-BDDB-F543982AF6A8.htm"
---

# Scale and rotate by reference

`SCALE` (`SC`) and `ROTATE` (`RO`) share **Home → Modify** (Mac **Modify**). Select objects, press **Enter**, then snap the fixed base point.

- For ordinary scaling enter a positive multiplier. For a known final size choose **Reference** (`R`) and pick the two ends of the current span.

- Enter the new length. An old length of 80 and target of 100 gives a uniform factor of 100/80 = 1.25 about the base.

![SC / 80 → 100 · RO / 35° → 90°](./assets/controls.svg)

- For rotation `R` accepts the old angle or two points in order. Type a new absolute angle. Changing 35° to 90° applies +55°.

- At the new value prompt choose **Points** for a target span or direction away from the pivot. Reversing an angle pair changes direction by 180°.

- Use **Copy** before **Reference** when the original must remain in place.
