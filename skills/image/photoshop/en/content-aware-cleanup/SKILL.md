---
name: photoshop-content-aware-cleanup
title: "Content-Aware Fill, Clone Stamp and Healing Brush sampling"
description: "Constrain the fill source, control clone alignment and tune healing diffusion for different textures."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Content-Aware Fill, Clone Stamp, Healing Brush, cleanup]
sources:
  - title: "Adjust Content-Aware Fill settings in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/remove-objects-fill-space/adjust-content-aware-fill-settings.html"
  - title: "Retouch images with Clone Stamp tool in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/heal-clone/retouch-images-with-the-clone-stamp-tool.html"
  - title: "Retouch large areas with Healing Brush in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/clean-restore-images/healing-brush-tool.html"
  - title: "内容识别，利用内容识别清除多余的杂物和路人教程 - 杂质曝光 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2015/140503.html"
---

# Content-Aware Fill, Clone Stamp and Healing Brush sampling

**Content-Aware Fill** synthesizes a patch from an allowed area. **Clone Stamp** copies pixels directly. **Healing Brush** blends sampled texture with the destination tone.

1. Select the area to replace with **Lasso (L)**, including a narrow margin. Choose `Edit > Content-Aware Fill` or search `Content-Aware Fill` with **Cmd+F** (Windows **Ctrl+F**).
2. Use **Sampling Brush Tool** to add or remove source pixels in the overlay. Exclude mismatched surfaces. Increase **Color Adaptation** for gradual tone changes and **Rotation Adaptation** for curved patterns.
3. Set **Output To > New Layer**. Deselect with **Cmd+D** (Windows **Ctrl+D**). For manual repair add a blank layer above the result and set **Sample > Current & Below** on the retouching tool.

![Sampling area · Target, Restricted source, Repaired edge](./assets/diagram.svg)

4. With **Clone Stamp (S)**, **Option-click** (Windows **Alt-click**) to sample. **Aligned** maintains a fixed source offset between strokes. Turn it off to restart each stroke at the original sample.
5. With **Healing Brush (J)**, sample the same way. Try **Diffusion 1–3** for detail and **5–7** for smooth gradients. Clone hard edges first to prevent color bleeding.

![Repair tools · Fill, Clone Stamp, Healing Brush](./assets/settings.svg)
