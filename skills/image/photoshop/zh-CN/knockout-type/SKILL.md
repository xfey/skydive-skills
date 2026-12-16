---
name: photoshop-knockout-type
title: "挖空深度、填充不透明度与图层组边界"
description: "比较浅挖空与深挖空的穿透范围，单独保留图层效果。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [挖空, 填充不透明度, 图层样式, 镂空字]
sources:
  - title: "在 Photoshop 中使用挖空创建纹理效果 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/apply-layer-effects/create-texture-effects-with-knockout.html"
  - title: "Photoshop 中的图层样式效果和选项 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/apply-layer-effects/layer-style-effects-and-options-overview.html"
---

# 挖空深度、填充不透明度与图层组边界

挖空用当前图层的不透明区域穿透下方图层。文字与形状仍可编辑。

1. 将文字层或形状层放在要穿透的图层上方。选中这些层，按 **Cmd+G**（Windows **Ctrl+G**）编组。要透出的图层放在组外下方。
2. 选中组内顶层，打开 `图层 > 图层样式 > 混合选项`。在 **高级混合** 选 **挖空 > 浅**，穿透到组的底部为止。

![挖空深度，无，浅，深 · 无背景层](./assets/diagram.svg)

3. **深** 穿过图层组直达 **背景** 图层。没有背景图层时透到透明区域。选 **无** 恢复普通混合。
4. 设 **填充不透明度 0%** 隐藏源填充，保留 **不透明度 100%** 以显示 **描边** 等效果。降低整体不透明度也会淡化效果。

![图层顺序，挖空层，组内内容，组外下层](./assets/settings.svg)
