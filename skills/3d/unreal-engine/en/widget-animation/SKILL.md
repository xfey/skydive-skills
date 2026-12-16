---
name: unreal-engine-widget-animation
title: "Widget animation tracks and playback"
description: "Animate visual properties without changing the underlying panel layout."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["UMG", "Widget Animation", "Play Animation"]
sources:
  - title: "Epic Games · Animating UMG Widgets in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/animating-umg-widgets-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · UMG UI Designer Quick Start Guide in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/umg-ui-designer-quick-start-guide-in-unreal-engine?application_version=5.5"
---

# Widget animation tracks and playback

**Widget Blueprint → Designer → Animations → + Animation**

Animate visual properties without changing the underlying panel layout.

- Name and select the animation to activate its timeline. Select a widget in Hierarchy and add its track through **+ Track**.

- At time 0 click the key diamond beside **Render Opacity** or **Render Transform**. Opacity 0 hides pixels while the layout slot remains allocated.

- Move the playhead and key translation, angle or scale. **Render Transform Pivot** in normalized coordinates sets the centre of rotation and scale.

![Track / Keys · Curve / Timing · Transform / Motion](./assets/controls.svg)

- Expand channels to edit key interpolation. Drag the playback range end to include the final key. Preview forward and reverse in Designer.

- In Graph drag the animation variable to **Play Animation**. Set Play Mode, Playback Speed and Num Loops to Play. Zero loops repeats indefinitely. Restore State returns properties to their starting values.
