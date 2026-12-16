---
name: affinity-photo-refine-selection
title: "Refine Edges brushes and output modes"
description: "Separate mixed edge pixels, control the transition and choose between a selection, a mask and new-layer outputs."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Refine Edges", "Feather", "Mask", "Foreground", "Matte", "Background"]
sources:
  - title: "Affinity Photo 2 · Refining pixel selection edges"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Selections/selections_refine.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Refine Edges brushes and output modes

Separate mixed edge pixels, control the transition and choose between a selection, a mask and new-layer outputs.

1. Open **Select > Refine Edges** with **⌘⌥R** (**Ctrl+Alt+R**). Use **Black & White** to read the alpha. Increase **Border width** to analyze a wider strip along the selection.

2. Paint **Matte** across both sides of uncertain edges. **Foreground** forces inclusion, **Background** excludes and **Feather** locally softens. Resize with **[** and **]**.

![Refine Edges brushes and output modes · Foreground · Matte · Background](./assets/controls.svg)

3. **Smooth** evens the contour. **Feather** widens the opacity transition. **Ramp** shifts the partially transparent boundary. Disable **Matte Edges** for straight edges that should ignore nearby texture.

4. Set **Output** to **Selection** for further edits or **Mask** for reversible hiding. **New Layer** and **New Layer With Mask** process fringe color for compositing. The latter retains an editable mask.
