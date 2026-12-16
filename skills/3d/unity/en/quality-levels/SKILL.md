---
name: unity-quality-levels
title: "Platform quality defaults and Graphics settings"
description: "Choose included quality tiers, set platform startup defaults and trace inherited rendering settings."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Project Settings", "Quality Levels", "Graphics", "VSync"]
sources:
  - title: "Unity 6 · Quality project settings reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-QualitySettings.html"
  - title: "Unity 6 · Graphics project settings reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-GraphicsSettings.html"
---

# Platform quality defaults and Graphics settings

**Edit → Project Settings → Quality**

Choose included quality tiers, set platform startup defaults and trace inherited rendering settings.

- Select a row to edit its values. Use the platform columns to include or exclude quality levels for each target.

- Use the **Default** dropdown under a platform column to select its startup quality. Editing a row alone does not change that platform default.

- Set **Render Pipeline Asset** for a level-specific pipeline. Clear the slot to inherit **Graphics → Default Render Pipeline**.

![Platform Included levels · Default Startup tier · Graphics Asset fallback](./assets/controls.svg)

- Several levels can share one URP Asset. Duplicate the asset before adjusting tier-specific shadow distance, render scale or MSAA independently.

- **Global Mipmap Limit** reduces highest available levels for eligible textures. Half resolution quarters the top-level pixel count. Inspect texture group exceptions.

- On desktop **VSync Count → Every V Blank** waits one refresh, **Every Second V Blank** waits two. At 60 Hz the nominal caps are 60 and 30 fps.
