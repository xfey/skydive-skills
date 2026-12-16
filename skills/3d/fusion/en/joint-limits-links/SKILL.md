---
name: fusion-joint-limits-links
title: "Joint limits, rest positions and motion ratios"
description: "Bound independent degrees of freedom and couple angles or linear travel with Motion Link."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Motion Limits", "Motion Link", "Drive Joints"]
sources:
  - title: "Autodesk Fusion · Joint Motion Limits"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-543C82D9-F1E8-42B3-9C34-31BB108AFAA3.htm"
  - title: "Autodesk Fusion · Drive Joints reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-5C53B081-B3A1-4D2C-8929-9494A9DD08F0.htm"
  - title: "Autodesk Fusion · Motion Link reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-074622A9-EC62-4A2E-9BBC-DB61748C869F.htm"
---

# Joint limits, rest positions and motion ratios

Right-click a joint → **Edit Motion Limits**. Select the **Motion Axis** to edit rotation or translation separately.

- Enable **Minimum** and **Maximum** for travel stops. **Rest** specifies a resting position within the interval. **Preview Motion** isolates that degree of freedom.

- **Design → Assemble → Motion Link** pairs two joint motions. Select the relevant degree of freedom on each and enter corresponding travel values.

![Joint travel and coupling](./assets/controls.svg)

- For a 2:1 reduction enter 360° and 180°. Enable **Reverse** for opposite rotation. For a 4 mm lead pair 360° of rotation with 4 mm of slide.

- **Animate** previews the link. Use **Assemble → Drive Joints** to enter a specific angle or distance. A quarter turn on the 4 mm link corresponds to 1 mm of travel.
