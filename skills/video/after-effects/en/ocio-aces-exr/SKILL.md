---
name: after-effects-ocio-aces-exr
title: "OpenColorIO and ACEScg EXR input and output"
description: "Apply an OCIO configuration, interpret linear media and keep the display transform separate from EXR output."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["OpenColorIO", "ACEScg", "EXR", "display transform"]
sources:
  - title: "OpenColorIO and ACES color management"
    url: "https://helpx.adobe.com/after-effects/desktop/adjust-colors/opencolorio-and-aces-color-management/opencolorio-aces-color-management.html"
  - title: "Basics of rendering and exporting in After Effects CC"
    url: "https://helpx.adobe.com/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
---

# OpenColorIO and ACEScg EXR input and output

OCIO converts input colors into the working space. Confirm the source primaries and transfer function separately for each file. The EXR extension alone does not identify them.

1. Choose `File > Project Settings > Color`, set depth to **32 bits per channel** and **Color Engine > OCIO color managed**. Choose the production’s **OCIO Config** or load **Custom OCIO Config**.

2. Set **Working Color Space > ACEScg**. Under **Display Color Space** choose the config’s rendering view for your monitor. View names depend on the config.

![Scene-linear pipeline · Input · Display view · Linear EXR](./assets/diagram.svg)

3. **Control-click** each source in **Project** (Windows **right-click**). Under **Interpret Footage > Main > Color > Override Media Color Space**, choose ACEScg for confirmed ACEScg images or the matching camera input for plates. Use the config’s raw space for data such as normals.

4. Use the display menu below the **Composition** viewer to compare views. Avoid adding a second display transform to the layer stack.

5. Add to **Render Queue** with **Cmd+M** (Windows **Ctrl+M**). Set **Output Module > Format > OpenEXR Sequence** and **Color > Output Color Space > ACEScg**. Reimport a frame as ACEScg and compare under the same view.
