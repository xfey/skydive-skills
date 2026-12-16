---
name: affinity-photo-export-slices
title: "Export Persona slices, scales and path components"
description: "Export layers or visible regions at several scales and keep changed slices synchronized with a folder."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Export Persona", "Create Slice", "Continuous", "Layers", "Slices", "Scale suffix"]
sources:
  - title: "Affinity Photo 2 · Exporting using Export Persona"
    url: "https://affinity.help/photo2/en-US.lproj/pages/ExportPersona/exportPersona.html"
  - title: "Affinity Photo 2 · Slices panel (Export Persona only)"
    url: "https://affinity.help/photo2/en-US.lproj/pages/ExportPersona/slicesPanel.html"
  - title: "Affinity Photo 2 · Layers panel (Export Persona only)"
    url: "https://affinity.help/photo2/en-US.lproj/pages/ExportPersona/exportPersona_layersPanel.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Export Persona slices, scales and path components

Export layers or visible regions at several scales and keep changed slices synchronized with a folder.

1. In **Export Persona > Layers**, select a layer or group and click **Create Slice** to export just that item. Draw a custom area with **Slice Tool** (**S**) to include all visible layers inside it.

2. Expand the entry in **Slices**. Add formats and size rows for **1x**, **2x** and **3x** under each. DPI affects the base size. At 144 DPI a 64 px slice exports at 32, 64 and 96 px respectively.

![Export Persona slices, scales and path components · Layers · Slices · Scale suffix](./assets/controls.svg)

3. In the path field combine **Slice name** with **Scale suffix**. This appends @2x or @3x and leaves 1x unsuffixed. A slash creates a subfolder. Copy the export setup to reuse the same rows on another slice.

4. Check the desired slices and click **Export Slices (n)**. Choose a folder to unlock **Continuous**, which re-exports affected slices when their contents change.
