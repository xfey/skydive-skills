---
name: fusion-shell-draft
title: "Shell offsets and draft reference planes"
description: "Choose which envelope stays fixed when adding thickness or tapering side faces."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Shell", "Draft", "Parting Line"]
sources:
  - title: "Autodesk Fusion · Shell a solid body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-83A14252-0009-42AA-AE7E-435F595DE41B.htm"
  - title: "Autodesk Fusion · Create a draft"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-83C650C2-E602-4BBC-AC9A-AB9A96F07B72.htm"
  - title: "Autodesk Fusion · Draft reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-DRAFT.htm"
---

# Shell offsets and draft reference planes

In **Design → Solid → Modify**, **Shell** offsets walls and **Draft** changes their inclination relative to a pull direction.

- In **Shell** select faces to remove for openings. Select the body in the Browser to hollow it with all exterior faces retained.

- **Inside** preserves the outside envelope. **Outside** grows outward. **Both** distributes thickness across the original surface. Small inside radii can collapse when the offset reaches the radius.

![Cross sections after modification](./assets/controls.svg)

- In **Draft → Fixed Plane** choose the reference plane and side faces. Their section at the plane stays fixed. A height h and angle α from straight give a lateral change of h × tan(α).

- **Parting Line** uses selected edges to separate draft regions. Set **Pull Direction**, choose the sides and reverse the angle to change which end widens.
