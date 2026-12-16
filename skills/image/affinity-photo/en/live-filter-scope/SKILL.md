---
name: affinity-photo-live-filter-scope
title: "Live filter scope, order and masking"
description: "Restrict a filter to a layer, group or selection and control which earlier effects feed it."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Live Filters", "Mask", "Layers", "Top level", "Nested", "Selection"]
sources:
  - title: "Affinity Photo 2 · Using live filters"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Layers/livefilters.html"
  - title: "Affinity Photo 2 · Layers panel (Photo Persona)"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panels/layersPanel.html"
---

# Live filter scope, order and masking

Restrict a filter to a layer, group or selection and control which earlier effects feed it.

1. Select a layer and use **Layer > New Live Filter Layer** or **Layers > Live Filters**. An active pixel selection initializes the filter mask with that coverage.

2. Drag the filter onto a layer or group to isolate its effect. Drag to the top level above several layers to process their combined result. Move it lower to exclude layers above.

![Live filter scope, order and masking · Top level · Nested · Selection](./assets/controls.svg)

3. Select the filter thumbnail. Use **Erase Brush Tool** to remove local coverage, **Paint Brush Tool** to restore or **Gradient Tool** for a graduated transition.

4. Double-click the filter to revise parameters. Close the dialog to retain an editable layer. **Merge** bakes the filter into the layer below. **Delete** removes only the filter.
