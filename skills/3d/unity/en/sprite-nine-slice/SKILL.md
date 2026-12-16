---
name: unity-sprite-nine-slice
title: "Sprite Editor borders and nine-slice resizing"
description: "Preserve corners while stretching or tiling edge and center regions."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Sprite Editor", "9-slice", "Sprite Renderer", "Sliced"]
sources:
  - title: "Unity 6 · 9-slice a sprite"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/sprite/9-slice/set-sprite-9slicing.html"
  - title: "Unity 6 · 9-slicing"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/sprite/9-slice/9-slicing.html"
---

# Sprite Editor borders and nine-slice resizing

**Project → Texture → Sprite (2D and UI) → Sprite Editor**

Preserve corners while stretching or tiling edge and center regions.

- Choose **Mesh Type → Full Rect** and Apply first. Tight geometry can cut into the border regions.

- Select the sprite rectangle. Drag green handles inward or enter **Border** L, R, T and B in source pixels.

- Keep opposing borders within the source dimensions. **Apply** in Sprite Editor writes the four guides to sprite metadata.

![Border Four guides · Sliced Stretch center · Tiled Repeat center](./assets/controls.svg)

- On **Sprite Renderer** set **Draw Mode → Sliced**. Corners retain size, edges stretch along one axis and the middle stretches along both.

- Choose **Tiled** for repeated details. Resize with **Size**, since Transform Scale changes corner thickness too.

- For uGUI assign the sprite to **Image → Source Image**, choose **Image Type → Sliced** and disable **Fill Center** for a hollow border.
