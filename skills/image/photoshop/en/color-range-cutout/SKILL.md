---
name: photoshop-color-range-cutout
title: "Color Range sampling, Fuzziness and localized selections"
description: "Control color similarity and spatial reach separately, then convert the preview to a soft mask."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Color Range, Fuzziness, mesh, product cutout, spill]
sources:
  - title: "Select color range in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/make-selections/freehand-selections/select-a-color-range-in-photoshop.html"
  - title: "Add and edit layer masks in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/add-layer-masks.html"
  - title: "工具抠图，色彩范围命令原理使用教程 - 其它抠图 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2020/148812.html"
  - title: "快速抠图，色彩范围抠图教程 - 其它抠图 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2015/137294.html"
---

# Color Range sampling, Fuzziness and localized selections

**Fuzziness** controls the tolerance around sampled colors. **Range** limits how far the selection extends from the sample points.

1. Choose `Select > Color Range` or press **Cmd+F** (Windows **Ctrl+F**) and search Discover for `Color Range`. Choose **Sampled Colors** and click a representative pixel.
2. Set the preview to **Selection**. **Shift-click** to add samples and **Option-click** (Windows **Alt-click**) to subtract them. White is selected, black excluded and gray partially selected.
3. Increase **Fuzziness** to admit more neighboring tones. Enable **Localized Color Clusters** and reduce **Range** to exclude distant matches. Leave it off for repeated colors across the frame.

![Backdrop selection · Blue sweep, Sampled colors, Inverted mask](./assets/diagram.svg)

4. If you sampled the area to hide, check **Invert**. Click **OK**, then **Add Layer Mask**. An adjustment layer created with the selection active also inherits this mask.
5. **Option-click** (Windows **Alt-click**) the mask thumbnail to inspect coverage. Paint solid areas black or white but keep the gray transitions at fine edges.

![Preview before inversion · Backdrop, Fine border, Solid product](./assets/settings.svg)
