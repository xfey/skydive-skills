---
name: photoshop-photo-restoration-colorize
title: "Photo restoration with Dust & Scratches, healing and Colorize"
description: "Remove dust through a mask, rebuild creases on a separate layer and steer Colorize with color points."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [photo restoration, Dust & Scratches, Colorize, Neural Filters]
sources:
  - title: "Apply Dust & Scratches filter in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/artistic-stylize-filters/apply-the-dust-and-scratches-filter.html"
  - title: "Retouch large areas with Healing Brush in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/clean-restore-images/healing-brush-tool.html"
  - title: "Colorize images with Neural Filters in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/neural-filters/colorize-images-with-neural-filters.html"
  - title: "旧照片，通过PS修复还原损坏的旧照片 - 旧照翻新 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2021/149656.html"
---

# Photo restoration with Dust & Scratches, healing and Colorize

Separate fine defects from long creases. Keep the restored tonal image below a separate color layer.

1. On an RGB scan press **Cmd+J** (Windows **Ctrl+J**) to duplicate the layer. Choose `Filter > Noise > Dust & Scratches`. Start at **Threshold 0** and increase **Radius** from **1 px** until tiny specks disappear.
2. Raise **Threshold** until grain returns without the dust. **Option-click** (Windows **Alt-click**) **Add Layer Mask** and paint white only over dusty areas.
3. On a blank layer use **Healing Brush (J)** with **Current & Below**. **Option-click** (Windows **Alt-click**) nearby paper and work along each crease in short sections. Clone across hard edges.

![Scan repair · Dust and crease, Restored values, Added color](./assets/diagram.svg)

4. Stamp visible with **Shift+Option+Cmd+E** (Windows **Shift+Alt+Ctrl+E**). Choose `Filter > Neural Filters` and enable **Colorize**. Download the filter if prompted. Place color points on clothing and foliage in the preview.
5. Output to **New Layer** and set **Color** mode. Use a mask to limit color spill. Automatic colors are estimates and can be changed without affecting the repaired luminance.

![Layers · Colorize, Crease repair, Dust & Scratches](./assets/settings.svg)
