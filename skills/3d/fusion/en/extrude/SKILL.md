---
name: fusion-extrude
title: "Extrude start, extent, taper and operation"
description: "Locate the start independently of the profile and control how the extruded volume meets existing bodies."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Extrude", "Thin Extrude", "To Object", "Taper Angle"]
sources:
  - title: "Autodesk Fusion · Extrude a solid body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-EXTRUDE-SOLID.htm"
  - title: "Autodesk Fusion · Extrude reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-EXTRUDE.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Extrude start, extent, taper and operation

Press **E** for **Design → Solid → Create → Extrude**. Select closed regions or a planar face. **Thin Extrude** adds wall thickness to an open or closed contour.

- **Start** uses **Profile Plane**, a numeric **Offset**, or an **Object** such as a face or plane. A 2 mm offset plus a 6 mm forward distance ends 8 mm from the profile.

- **Two Sides** sets separate extents. For **Symmetric**, entering 6 mm as **Half Length** gives 12 mm total, as **Whole Length** gives 6 mm total.

![Extrusion from a displaced start](./assets/controls.svg)

- **Distance** fixes depth. **To Object** follows a selected boundary. **All** crosses visible bodies in that direction. **Taper Angle** inclines the side walls. Reverse the sign to reverse the taper.

- **Join** adds material, **Cut** removes it and **Intersect** retains overlap. **New Body** keeps a separate solid in the active component. **New Component** gives it its own assembly identity.
