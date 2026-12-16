---
name: unity-import-presets
title: "Preset exclusions and filtered importer defaults"
description: "Capture selected importer settings and layer general and path-specific defaults in application order."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Presets", "Preset Manager", "Filter", "Importer"]
sources:
  - title: "Unity 6 · Create a preset asset"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/presets-creating-using.html"
  - title: "Unity 6 · Preset Manager project settings reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-PresetManager.html"
---

# Preset exclusions and filtered importer defaults

**Inspector → Select Preset → Create New**

Capture selected importer settings and layer general and path-specific defaults in application order.

- Select an imported asset and click the sliders icon at the top right of its importer. Save the current settings as a preset asset.

- Inspect the preset and right-click a property to **Exclude Property**. Excluded fields keep the destination value when the preset is applied.

- On a matching importer pick the preset in the selector to preview it. Close the selector and choose **Apply** to reimport.

![Preset Included fields · Filter Match path · Reset Existing asset](./assets/controls.svg)

- In **Edit → Project Settings → Preset Manager → Add Default Preset**, choose the importer type and assign the asset.

- Leave **Filter** empty for a broad default. Narrow another entry with `glob:"Art/*.fbx"`. Matching entries apply top to bottom, later values winning.

- Defaults run on first import. For an existing asset use the importer's **Reset** then **Apply**. Reimport alone preserves saved settings.
