---
name: unity-rect-anchors
title: "Rect Transform anchors, stretch and pivot presets"
description: "Read normalized anchor spans, pixel offsets and modifier-assisted preset changes."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["uGUI", "Rect Transform", "Anchor Presets", "Pivot"]
sources:
  - title: "uGUI 2.0 · Basic Layout"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/UIBasicLayout.html"
  - title: "uGUI 2.0 · Rect Transform"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/class-RectTransform.html"
---

# Rect Transform anchors, stretch and pivot presets

**Inspector → Rect Transform → Anchor Presets**

Read normalized anchor spans, pixel offsets and modifier-assisted preset changes.

- Select a Canvas child and press **T** for Rect Tool. Open the small anchor diagram in Inspector.

- **Anchor Min/Max** use parent coordinates from (0,0) lower left to (1,1) upper right. Coincident X anchors expose Pos X and Width.

- Separate the X anchors for **Left/Right** insets. Width equals parent width × anchor span − Left − Right. Separated Y anchors expose Top/Bottom.

![Fixed Pos X + Width · Stretch Left + Right · Pivot Resize origin](./assets/controls.svg)

- For a 600-wide parent, full horizontal stretch with 24 on each side gives 552. A wider parent adds the same extra width to the child.

- Click a preset to change anchors. Hold **Shift** to set pivot too, **Option** (Alt) to set position too, or both to align all three.

- **Pivot** is normalized inside the child. Rotation, scaling and content-driven resizing use it as origin. Pivot Y = 1 keeps the top fixed as height grows.
