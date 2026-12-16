---
name: photoshop-blend-if-compositing
title: "混合颜色带分离滑块合成纹理"
description: "拆分黑白滑块，让印花避开深色褶皱，并透出底材上的反光。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [混合颜色带, 混合选项, 分离滑块, 纹理合成, 去白底]
sources:
  - title: "使用 Photoshop 中的高级混合选项"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/apply-layer-effects/use-advanced-blending-options.html"
  - title: "Working with Layer Blend If Sliders in Adobe Photoshop - Retouching Academy"
    url: "https://retouchingacademy.com/working-with-layer-blend-if-sliders-in-adobe-photoshop/"
---

# 混合颜色带分离滑块合成纹理

把印花放在布料或漆面上方。第一条滑块判断印花自身的亮度，第二条判断下方合成画面的亮度。

1. 选中印花图层，双击图层名称旁的空白处，或选 `图层 > 图层样式 > 混合选项`。把 **混合颜色带** 设为 **灰色**。
2. 印花带白纸底时，将 **本图层** 白色滑块左移到 **240**，按住 **Option**（Windows **Alt**）把左半边拖到 **190**。亮度从 190 到 240 逐渐淡出，超过 240 完全隐藏。要保留白色油墨时跳过这一步。

![本图层白色滑块分离后去掉亮纸底并留下深色油墨](./assets/paper.svg)

3. 在 **下一图层** 将黑色滑块移到 **20**，按住 **Option**（Windows **Alt**）把右半边拖到 **65**。白色滑块移到 **235**，再拆开左半边拖到 **185**。印花下方最深的褶皱和最亮的反光会透出来。
4. 第二条滑块在 **65 到 185** 之间保留印花。出现硬边时，拉大对应两半的间距。把两半拖回重合位置即可合拢。

![下一图层的暗部过渡为 20 到 65，高光过渡为 185 到 235](./assets/surface.svg)
