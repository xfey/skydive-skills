---
name: unreal-engine-ui-scaling
title: "DPI scaling curves and Common UI styles"
description: "Scale the viewport layout globally and share style definitions across controls."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["DPI Scaling", "Common UI", "CommonButtonStyle"]
sources:
  - title: "Epic Games · Scaling UI for Different Devices in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/scaling-ui-for-different-devices-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Overview of Advanced Multiplatform User Interfaces With Common UI for Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-advanced-multiplatform-user-interfaces-with-common-ui-for-unreal-engine?application_version=5.6"
  - title: "Epic Games · Common UI Quickstart Guide for Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/common-ui-quickstart-guide-for-unreal-engine?application_version=5.6"
---

# DPI scaling curves and Common UI styles

**Project Settings → Engine → User Interface → DPI Scaling**

Scale the viewport layout globally and share style definitions across controls.

- Choose **DPI Scale Rule**. Shortest Side uses the smaller viewport dimension. Horizontal or Vertical locks evaluation to one axis.

- Edit **DPI Curve** keys with pixel dimension on X and scale on Y. With Shortest Side, a key at (1080,1) gives unit scale for 1920×1080 before Application Scale.

- Preview multiple **Screen Size** presets in Designer. Anchors react to remaining layout space. Scale Boxes additionally scale their own content.

![DPI / Scale curve · Style / Shared states · Widgets / Reuse](./assets/controls.svg)

- Enable **Common UI** in Plugins. For input routing set Engine → General Settings → Game Viewport Client Class to **CommonGameViewportClient** and restart.

- Create a Blueprint class derived from **CommonButtonStyle**, edit its normal, hovered and pressed brushes, and assign it to the Style of CommonButtonBase widgets. Use CommonTextStyle for reusable typography.
