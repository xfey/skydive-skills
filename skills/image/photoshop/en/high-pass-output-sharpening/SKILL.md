---
name: photoshop-high-pass-output-sharpening
title: "Output sharpening with High Pass and Smart Sharpen"
description: "Set the sharpening radius at final pixel dimensions, control edge contrast and mask out smooth areas."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [High Pass, Smart Sharpen, output sharpening, Overlay]
sources:
  - title: "Sharpen images with Smart Sharpen in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/smart-filters/sharpen-controls-with-smart-sharpen.html"
  - title: "Best photo sharpening tricks in Photoshop, STOP ruining your photos. - PhotoshopCAFE"
    url: "https://photoshopcafe.com/best-photo-sharpening-tricks-photoshop-stop-ruining-photos/"
  - title: "锐化教程，高反差与锐化的关系 - 模糊锐化 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2018/146993.html"
  - title: "锐化效果，做好锐化是如何提升照片品质的 - 模糊锐化 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2017/145006.html"
---

# Output sharpening with High Pass and Smart Sharpen

Set the radius after resizing. Radius controls edge width in output pixels, while layer opacity or Amount controls contrast.

1. Flatten a duplicate and resize with **Option+Cmd+I** (Windows **Alt+Ctrl+I**) for `Image > Image Size`. View at **100%** with **Cmd+1** (Windows **Ctrl+1**). Duplicate the output layer with **Cmd+J** (Windows **Ctrl+J**).
2. For **High Pass**, desaturate the copy with **Shift+Cmd+U** (Windows **Shift+Ctrl+U**) and convert it to a Smart Object. Choose `Filter > Other > High Pass`. Try **0.7–1.2 px** for a 1600 px image.
3. Stop when outlines appear on gray but broad color patches are absent. Set **Overlay** at **40–70% Opacity**.

![Edge profile · Soft transition, Narrow boost, Halo too wide](./assets/diagram.svg)

4. Alternatively start with a fresh color copy above the base alone. Choose `Filter > Sharpen > Smart Sharpen`, **Remove > Lens Blur**, **Amount 80%**, **Radius 0.6 px**, **Reduce Noise 10%**.
5. **Option-click** (Windows **Alt-click**) **Add Layer Mask** to hide the sharpened copy. Paint white on selected edges. Reduce radius for wide halos or opacity for excessive contrast.

![Output at 1600 px · High Pass, Smart Sharpen, Layer mask](./assets/settings.svg)

![Edge sharpening illustrated before and after](./assets/before-after.png)
