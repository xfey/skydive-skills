---
name: illustrator-icon-export
title: "Export an icon family as SVG and scaled PNGs"
description: "Collect grouped icons separately, preserve intended padding and export named 1×, 2× and vector files."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Asset Export, SVG, PNG, Export for Screens, pixel preview]
sources:
  - title: "Collect and export assets from the Asset Export panel"
    url: "https://helpx.adobe.com/illustrator/desktop/save-and-export/export-files-to-different-formats/collect-and-export-assets-from-asset-export-panel.html"
  - title: "Export artboards and assets for screens"
    url: "https://helpx.adobe.com/illustrator/desktop/save-and-export/export-files-to-different-formats/export-artboards-and-assets-for-screens.html"
  - title: "Draw pixel-perfect art"
    url: "https://helpx.adobe.com/illustrator/desktop/measure-and-align/grids-and-guides/draw-pixel-perfect-art.html"
---

# Export an icon family as SVG and scaled PNGs

Asset bounds follow the artwork. When a 20 px drawing must sit inside a 24 px canvas, use `File > Export > Export for Screens` and select **Artboards** to preserve padding.

1. Press **Option+Cmd+Y** (Windows **Alt+Ctrl+Y**) for `View > Pixel Preview` to inspect small icons. Group each icon separately with **Cmd+G** (Windows **Ctrl+G**) so its parts travel together.
2. Select the groups, right-click and choose **Collect for Export > As Multiple Assets**. In `Window > Asset Export` rename each thumbnail, for example **pin** and **sun**.

![Choose the export boundary · Tight asset · 20 px · Padded artboard · 24 px](./assets/setup.svg)

3. Select the thumbnails. Use **Add Scale** to create rows for **1x PNG**, **2x PNG** with suffix **@2x**, and **SVG** with no suffix.
4. Open the panel menu’s **Format Settings**. Set PNG background to transparent. For SVG start at three decimal places and increase precision if fine curves shift.
5. Click **Export** and choose the folder. A **24 px** asset produces **24 px** and **48 px** PNGs. Source edits refresh the thumbnails. Export again to update the files.

![One icon, three outputs · Scale and suffix settings · Two PNG sizes and one SVG](./assets/result.svg)
