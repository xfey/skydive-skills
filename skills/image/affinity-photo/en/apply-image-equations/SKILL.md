---
name: affinity-photo-apply-image-equations
title: "Apply Image source and destination equations"
description: "Blend an external image or another layer onto a pixel target with explicit channel arithmetic."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Apply Image", "Equations", "Channels", "Load Image", "Destination", "Red output"]
sources:
  - title: "Affinity Photo 2 · Apply Image"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/imageBlending.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Apply Image source and destination equations

Blend an external image or another layer onto a pixel target with explicit channel arithmetic.

1. Duplicate the target pixel layer with **⌘J** (**Ctrl+J**). Open **Filters > Apply Image**. Click **Load Image** or drag a layer from **Layers** onto the dialog.

2. Use **Scale Horizontal To Fit** and **Scale Vertical To Fit** independently. Clearing both preserves native dimensions. **Use Current Layer As Source** enables operations on the target’s own channels.

![Apply Image source and destination equations · Load Image · Destination · Red output](./assets/controls.svg)

3. Enable **Equations**, set **Equation Color Space** to RGB and use S for source and D for destination. Enter `(SR+DR)/2` for red to average both red channels. Set green and blue to `DG` and `DB` to keep them.

4. Set **Blend Mode** and **Opacity** for the final mixture. **Apply** writes the result to one layer. The loaded source is no longer independently adjustable in that result.
