---
name: fusion-hole-thread
title: "Hole seats, clearance and modeled threads"
description: "Separate hole placement and seat geometry from tap type, thread length and representation."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Hole", "Thread", "Modeled", "Clearance"]
sources:
  - title: "Autodesk Fusion · Hole reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-3A76B269-8C8D-437B-8F4A-85D0B2BBA492.htm"
  - title: "Autodesk Fusion · Thread reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-C37E8172-DE94-4EB0-AFE3-9D3172328441.htm"
  - title: "Autodesk Fusion · Create a hole in a solid body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-0DFCBD4F-5130-4CC9-B1A7-23C88147752A.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Hole seats, clearance and modeled threads

Press **H** for **Solid → Create → Hole**. **At Point** locates one hole with edge references. **From Sketch** uses points selected with **⌘** (**Ctrl** on Windows).

- **Hole Type** sets the entrance. **Simple** has no recess. **Counterbore** takes diameter and depth. **Countersink** takes diameter and included angle.

- Under **Hole Tap Type**, **Clearance** provides passage for a fastener. **Tapped** defines an internal thread. Set hole depth separately from thread depth.

![Hole sections](./assets/controls.svg)

- For an existing cylindrical face choose **Create → Thread**. Set **Thread Type**, **Size**, **Designation** and **Class**. Clear **Full Length** for an offset start and limited length.

- Leave **Modeled** off for a cosmetic thread. Enable it to cut actual helical geometry into the face, including for mesh export. Mesh refinement alone cannot produce cosmetic threads.
