---
name: fusion-sheet-metal-flat-pattern
title: "Unfold edits and flat pattern DXF layers"
description: "Cut across bends in the timeline and export manufacturing outlines with optional bend lines."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Unfold", "Refold", "Flat Pattern", "DXF"]
sources:
  - title: "Autodesk Fusion · Unfold sheet metal bodies"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/GUID-5125C823-D9CC-4086-93E0-8A2D6EB5E55B.htm"
  - title: "Autodesk Fusion · Sheet metal flat patterns"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/GUID-121F6E58-0459-4552-85EF-319F44324AE6.htm"
  - title: "Autodesk Fusion · Use flat pattern in sheet metal"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/GUID-7EBD9424-C264-4B0B-9655-811454A922E9.htm"
  - title: "Autodesk Fusion · Export flat pattern as DXF"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/GUID-9C211F95-7739-460F-BCA4-100AF6A444A2.htm"
---

# Unfold edits and flat pattern DXF layers

**Unfold** creates a temporary modeling state. **Flat Pattern** maintains a separate developed representation for output.

- **Sheet Metal → Modify → Unfold** takes a stationary face and highlighted bends. Use **Select all bends** for the entire body or select only those crossed by the edit.

- Create a hole or extruded cut on the unfolded sheet. Click **Refold** to carry the edit back into the folded model. The timeline records the sequence.

![Two ways to flatten sheet metal](./assets/controls.svg)

- **Create → Create Flat Pattern** uses a stationary face for orientation. Activate the flat pattern in the Browser. Use **Update Flat Pattern** if the folded model has changed.

- **Export DXF** separates outlines, bend **Center lines** and **Extent lines** onto layers. Omit bend lines for contour-only output. **Convert splines to polylines** uses **Tolerance** as the maximum deviation.
