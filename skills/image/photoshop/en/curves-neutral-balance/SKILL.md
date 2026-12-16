---
name: photoshop-curves-neutral-balance
title: "Curves gray point, RGB samplers and channel correction"
description: "Read neutral patches at two brightness levels and correct residual shadow color without shifting the highlights."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Curves, white balance, gray point, Info, color cast]
sources:
  - title: "Adjust color and tone with Levels and Curves eyedroppers in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-corrections/adjust-color-tone-levels-curves-eyedroppers.html"
  - title: "View pixel color values in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/selective-color-adjustments/view-pixel-color-values-in-an-image.html"
  - title: "偏蓝色，五个校正偏色照片的方法 - 校正偏色 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2016/143340.html"
---

# Curves gray point, RGB samplers and channel correction

Use a gray card or known neutral material. A white reflection with a clipped channel cannot tell you the color of the light.

1. Open `Window > Info`. With **Color Sampler Tool** set to **5 by 5 Average**, mark a mid-gray patch and a darker neutral patch.
2. Add `Layer > New Adjustment Layer > Curves`. Select the middle gray eyedropper in **Properties** and click the mid-gray patch.
3. Read the corrected RGB values in **Info**. Add a second **Curves** layer so those readings become its inputs. In the channel with the residual cast, anchor the balanced midtone at equal input and output.

![Blue channel · Shadow 52 · 53 · 67, Blue 67 → 53, Neutral 52 · 53 · 53](./assets/diagram.svg)

4. For example, a shadow reading **52 / 53 / 67** has excess blue. In **Blue**, set **Input 67** and lower **Output** toward **53**. Watch the midtone sample. **Color** blend mode preserves luminosity.
5. For mixed lighting, group both adjustments with **Cmd+G** (Windows **Ctrl+G**) and mask the group to areas under the same light as the neutral sample.

![Sample readings · Mid-gray, Blue shadow, Mixed light](./assets/settings.svg)
