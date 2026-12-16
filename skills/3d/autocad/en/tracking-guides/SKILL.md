---
name: autocad-tracking-guides
title: "Ortho, polar angles and object snap tracking"
description: "Constrain a direction or intersect alignment paths acquired from existing geometry."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Polar Tracking", "POLARMODE", "Object Snap Tracking", "DS", "DSETTINGS", "F8", "F10", "F11"]
sources:
  - title: "AutoCAD · Function Key Reference"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-ACAA0279-047D-458E-889F-60BBFDD40489.htm"
  - title: "AutoCAD · POLARMODE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D91628CC-9975-4DBF-8D02-10B23A6F3ED5.htm"
  - title: "AutoCAD · Object Snap Tracking"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-6FB309A8-2696-4383-8277-950E9E2756A8.htm"
  - title: "AutoCAD · About Polar Tracking and PolarSnap"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-7EC3C63D-EA4E-4E65-A676-C3A3627E3F19.htm"
  - title: "AutoCAD for Mac · DSETTINGS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-22D029BC-354B-4D7D-B800-B5308C377D6C.htm"
---

# Ortho, polar angles and object snap tracking

**F8** locks Ortho to horizontal or vertical in the current drawing plane. **F10** activates Polar Tracking. Enabling either switches the other off.

- `DSETTINGS` (`DS`) → **Polar Tracking** sets an increment such as 30° and optional additional angles. Choose absolute angles or measure relative to the last segment.

- Move along a displayed path and type a length for direct distance entry. Between guides the pointer is free with polar tracking.

![Ortho / F8 · Polar / F10 · Two guides / F11](./assets/controls.svg)

- With running snaps (**F3**) active, enable **F11**. Pause on a snap marker until a small plus appears, then move away without clicking.

- Acquire a second point and click where the two alignment paths meet. Hover over a marked point again to release it.

- `POLARMODE` bit 2 extends object snap tracking to polar angles. Bit 8 requires **Shift** to acquire points instead of automatic acquisition.
