---
name: fusion-rib-web
title: "Rib and Web growth directions"
description: "Turn open profiles into thin supports parallel or normal to the sketch plane."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Rib", "Web", "To Next"]
sources:
  - title: "Autodesk Fusion · Create a rib"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-RIB.htm"
  - title: "Autodesk Fusion · Create a web"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-WEB.htm"
  - title: "Autodesk Fusion · Rib reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-RIB.htm"
  - title: "Autodesk Fusion · Web reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-WEB.htm"
---

# Rib and Web growth directions

Choose **Solid → Create → Rib** or **Web** according to the direction from the sketch toward the supporting solid.

- **Rib** grows from an open profile parallel to its sketch plane. Draw the exposed edge in side view. The thickness spans across that plane.

- **Web** projects a line network perpendicular to the sketch plane. Draw the layout in plan view and point the depth toward the receiving faces.

![Depth relative to the sketch plane](./assets/controls.svg)

- **Symmetric** puts half the total thickness on either side of the profile. With a one-sided thickness, flip the side to retain the intended reference boundary.

- **To Next** extends to the nearest face. Use **Distance** to specify depth directly. If the preview grows away from the solid, reverse the growth direction.
