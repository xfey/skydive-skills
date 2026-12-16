---
name: photoshop-protected-content-aware-scale
title: "Content-Aware Scale with alpha channel protection"
description: "Control the scaling anchor, mix conventional and content-aware scaling and protect selected regions from distortion."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Content-Aware Scale, Protect, alpha channel, aspect ratio]
sources:
  - title: "Use Content-Aware Scale in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/crop-resize-transform/resize-adjust-resolution/preserve-visual-content-when-scaling-images.html"
  - title: "Protect content when scaling in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/crop-resize-transform/resize-adjust-resolution/specify-content-to-protect-when-scaling.html"
---

# Content-Aware Scale with alpha channel protection

Content-Aware Scale redistributes distortion into low-detail areas. Check straight edges and repeated patterns for uneven spacing.

1. Duplicate the pixel layer with **Cmd+J** (Windows **Ctrl+J**) and hide the original. Select the regions whose proportions must stay fixed with **Lasso (L)**.
2. Choose `Select > Save Selection` and name the new channel **Keep**. Deselect with **Cmd+D** (Windows **Ctrl+D**). In **Channels** the protected area should be white.
3. Return to RGB. Choose `Edit > Content-Aware Scale` or press **Shift+Option+Cmd+C** (Windows **Shift+Alt+Ctrl+C**). Select **Keep** under **Protect**. **Protect Skin Tones** automatically favors skin-colored areas.

![Protected scaling · Original, Keep channel, Width 85%](./assets/diagram.svg)

4. Pick a fixed anchor in the options bar’s reference point grid. Unlink **W** and **H** to scale one axis by dragging a side handle or entering a percentage.
5. **Amount** blends conventional scaling (**0%**) with fully content-aware scaling (**100%**). Reduce it if local distortions appear. Press **Return** (Windows **Enter**) to commit.

![Content-Aware Scale · White, Black, Scale](./assets/settings.svg)
