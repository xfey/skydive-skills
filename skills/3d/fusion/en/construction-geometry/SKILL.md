---
name: fusion-construction-geometry
title: "Construction planes, axes and intersection points"
description: "Build associative references from faces, paths and points for sketches, splits or rotation axes."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Construct", "Midplane", "Plane Along Path", "Axis"]
sources:
  - title: "Autodesk Fusion · Construction geometry"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-CONSTRUCT-TOOLS.htm"
  - title: "Autodesk Fusion · Create a midplane"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-CONSTRUCT-MIDPLANE.htm"
  - title: "Autodesk Fusion · Create a plane along path"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-CONSTRUCT-PLANE-ALONG-PATH.htm"
  - title: "Autodesk Fusion · Create an axis through two points"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-CONSTRUCT-AXIS-THROUGH-TWO-POINTS.htm"
---

# Construction planes, axes and intersection points

Open **Design → Construct**. Choose the reference that should govern the feature after upstream edits.

- **Offset Plane** follows one planar face at a distance. **Midplane** bisects two parallel faces. **Plane At Angle** pivots around a line or linear edge.

- **Tangent Plane** touches a cylindrical face at a chosen angular position. **Plane Through Three Points** uses three noncollinear locations to define orientation.

![Positioning a construction plane](./assets/controls.svg)

- **Plane Along Path** is normal to the path tangent. **Proportional** at 0.5 tracks halfway as length changes. **Absolute** retains the distance from the path start.

- **Axis Through Two Points** defines a rotation line. **Axis Through Cylinder/Cone/Torus** recovers a center axis. **Point Through Three Planes** requires a unique common intersection.
