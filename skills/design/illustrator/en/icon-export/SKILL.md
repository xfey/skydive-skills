---
name: illustrator-icon-export
title: "Asset Export and Export for Screens: bounds, scales and SVG precision"
description: "Asset Export tracks selected objects, while Export for Screens preserves artboard bounds for multi-scale PNG and SVG output."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Asset Export, SVG, PNG, Export for Screens, Pixel Preview]
sources:
  - title: "Collect and export assets from the Asset Export panel"
    url: "https://helpx.adobe.com/illustrator/desktop/save-and-export/export-files-to-different-formats/collect-and-export-assets-from-asset-export-panel.html"
  - title: "Export artboards and assets for screens"
    url: "https://helpx.adobe.com/illustrator/desktop/save-and-export/export-files-to-different-formats/export-artboards-and-assets-for-screens.html"
  - title: "Draw pixel-perfect art"
    url: "https://helpx.adobe.com/illustrator/desktop/measure-and-align/grids-and-guides/draw-pixel-perfect-art.html"
---

# Asset Export and Export for Screens: bounds, scales and SVG precision

Use asset bounds for a tight crop and artboards for fixed dimensions including transparent margins.

1. **Collect.** Group each unit with **Cmd+G** (Windows **Ctrl+G**). Right-click and choose **Collect for Export > As Multiple Assets**. Rename the thumbnails in `Window > Asset Export`.
2. **Choose bounds.** Open `File > Export > Export for Screens` (**Option+Cmd+E**, Windows **Alt+Ctrl+E**). Choose **Assets** or **Artboards**. A centered 20 px object on a 24 px artboard gets 2 px on each side only with artboard export.

![Choose the export boundary · Tight asset · 20 px · Padded artboard · 24 px](./assets/setup.svg)

3. **Set scales.** Use **Add Scale** for separate **1x PNG**, **2x PNG** and **SVG** rows. Add the suffix `@2x` to distinguish the larger bitmap. A 24 px width yields 24 and 48 pixels.
4. **Tune formats.** In **Format Settings**, set the PNG background to transparent. SVG **Decimal** controls coordinate rounding. Start at 3 and increase for small curves that lose detail.
5. **Refresh files.** `View > Pixel Preview` (**Option+Cmd+Y**, Windows **Alt+Ctrl+Y**) reveals pixel alignment. Source edits refresh collected thumbnails automatically. Export again to update files on disk.

![Export scales and formats · Scale and suffix settings · Two PNG sizes and one SVG](./assets/result.svg)
