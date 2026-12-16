---
name: photoshop-seamless-pattern
title: "Pattern Preview, tile boundaries and pattern fills"
description: "Edit a repeating tile across opposite edges and control the saved pattern’s scale on a fill layer."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Pattern Preview, seamless tile, Define Pattern, textile]
sources:
  - title: "Create repeating patterns with Pattern Preview in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/apply-painting-techniques/create-fill-with-patterns/create-a-new-pattern.html"
  - title: "Pattern Preview best practices in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/apply-painting-techniques/create-fill-with-patterns/pattern-preview-best-practices.html"
  - title: "Define image patterns in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/clean-restore-images/define-an-image-as-a-preset-pattern.html"
---

# Pattern Preview, tile boundaries and pattern fills

The full canvas defines the repeat period along each axis. **Pattern Preview** is unavailable in artboard documents.

1. Choose `View > Pattern Preview` or press **Cmd+F** (Windows **Ctrl+F**) and search `Pattern Preview`. Drag an element across an edge to see it continue at the opposite edge.
2. Convert elements to Smart Objects before transforming. Use **Cmd+J** (Windows **Ctrl+J**) for another instance and **Cmd+T** (Windows **Ctrl+T**) to rotate or scale it. Repeated previews follow the original automatically.

![Tile boundaries · Cross the edge, Repeat, Stagger](./assets/diagram.svg)

3. Zoom out to inspect spacing across several repeats. Clear the selection with **Cmd+D** (Windows **Ctrl+D**) to use the full canvas, then choose `Edit > Define Pattern`.
4. In a larger document choose `Layer > New Fill Layer > Pattern`. Test **100%** for seams and **25%** for obvious bands. Define a new preset after changing the source tile.

![Repeat controls · Tile bounds, Original scale, Quarter scale](./assets/settings.svg)
