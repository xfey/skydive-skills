---
name: affinity-photo-psd-smart-objects
title: "PSD Smart Object import and export fidelity"
description: "Import supported Smart Objects as embedded documents and choose which PSD properties remain editable."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["PSD", "Compatibility mode", "Smart Object", "Preserve accuracy", "Preserve editability"]
sources:
  - title: "Affinity Photo 2 · Placing content"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Media/placeImages.html"
  - title: "Affinity Photo 2 · Settings"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/preferences.html"
  - title: "Affinity Photo 2 · Export Settings"
    url: "https://affinity.help/photo2/en-US.lproj/pages/ExportPersona/exportSettings.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# PSD Smart Object import and export fidelity

Import supported Smart Objects as embedded documents and choose which PSD properties remain editable.

1. Before opening a PSD, enable **Settings > General > Import PSD smart objects where possible**. Eligible Smart Objects become embedded documents. By default they become pixel layers. Linked Smart Objects are excluded from embedded conversion.

2. Enable **Import PSD text as text rather than bitmap** for editable type. **File > Place** treats a PSD as a document resource. Editing an embedded PSD converts its internal content to Affinity data.

![PSD Smart Object import and export fidelity · Smart Object · Preserve accuracy · Preserve editability](./assets/controls.svg)

3. Press **⌘⌥⇧S** (**Ctrl+Alt+Shift+S**) for **File > Export** and select PSD. **Compatibility mode** improves readability in other apps. **Rasterize all layers** retains layer structure while rendering each layer.

4. For gradients, adjustments and effects choose **Preserve accuracy** to rasterize that property or **Preserve editability** to transfer supported settings. Retain the .afphoto master for native live filters.
