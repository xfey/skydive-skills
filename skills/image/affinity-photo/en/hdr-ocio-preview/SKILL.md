---
name: affinity-photo-hdr-ocio-preview
title: "32-bit HDR preview and OpenColorIO transforms"
description: "Separate display exposure and view transforms from color-space conversions in a floating-point layer stack."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["OpenColorIO", "32-bit Preview", "HDR", "Scene linear", "Display Transform", "Monitor"]
sources:
  - title: "Affinity Photo 2 · Using OpenColorIO"
    url: "https://affinity.help/photo2/en-US.lproj/pages/HDR/ocio.html"
  - title: "Affinity Photo 2 · 32-bit Preview"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panels/32bitPanel.html"
  - title: "Affinity Photo 2 · OpenColorIO adjustment"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Adjustments/adjustment_ocio.html"
---

# 32-bit HDR preview and OpenColorIO transforms

Separate display exposure and view transforms from color-space conversions in a floating-point layer stack.

1. In a 32-bit RGB document open **Window > 32-bit Preview**. Lower **Preview Exposure** to inspect values above display white. **Preview Gamma** also affects viewing only.

2. In **Settings > Color**, select an **OpenColorIO Configuration File** and set the search folder for its resources. Restart Photo to activate the configuration.

![32-bit HDR preview and OpenColorIO transforms · Scene linear · Display Transform · Monitor](./assets/controls.svg)

3. Choose **OCIO Display Transform** in the preview panel and select a display and view from the configuration. **ICC Display Transform** uses profile-based display management instead.

4. For a transform inside the document add an **OCIO** adjustment and specify **Source Color Space** and **Destination Color Space**. For a temporary working space, apply the inverse above the intervening edits.
