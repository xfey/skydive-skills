---
name: unity-grid-increments
title: "Absolute grid alignment and incremental transforms"
description: "Keep an initial offset during stepped moves or remove it on selected world axes."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Grid and Snap", "Global", "Align Selected"]
sources:
  - title: "Unity 6 · Grid and Snap toolbar overlay"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/GridAndSnapOverlay.html"
  - title: "Unity 6 · Move, rotate, and scale in increments"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/SnapIncrements.html"
---

# Absolute grid alignment and incremental transforms

**Scene → Grid and Snap → Snapping**

Keep an initial offset during stepped moves or remove it on selected world axes.

- Open the arrow beside the magnet. **Grid Size** controls Move increments and grid spacing. Unlink axes for different steps.

- For automatic **Snap to Grid**, choose **W** and Tool Settings → **Global**. Toggle snapping with the backslash key.

- For one correction use **Align Selected** and choose X, Y or Z. **⌘+backslash** (Ctrl+backslash) pushes the selection to the grid on all axes.

![X = 0.2 Starting offset · X = 1.2 Relative +1 · X = 1.0 Nearest grid line](./assets/controls.svg)

- Disable automatic snapping and hold **⌘** (Ctrl) while dragging a gizmo for relative increments. Starting at X = 0.2, one +1 step lands at 1.2.

- Set **Rotate** in degrees and **Scale** in scale increments independently. A 15° turn takes six steps per quarter turn.

- **Grid Visual → Grid Plane** changes the displayed plane. Hiding the grid leaves the snap switch untouched.
