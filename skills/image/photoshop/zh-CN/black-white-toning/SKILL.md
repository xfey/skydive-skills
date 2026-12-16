---
name: photoshop-black-white-toning
title: "黑白调整的分色灰阶与渐变映射着色"
description: "按原始色相调节灰阶亮度，再按明度映射阴影色与高光色。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [黑白, 黑白风光, 渐变映射, 双色调]
sources:
  - title: "在 Photoshop 中将彩色图像转换为黑白图像 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-effects-techniques/convert-a-color-image-to-black-and-white.html"
  - title: "使用曲线调整来调整颜色和色调 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-corrections/adjust-color-and-tone-with-curves.html"
  - title: "Hidden Photographic toning presets in Photoshop, Color grade Photoshop with Gradient Maps - PhotoshopCAFE"
    url: "https://photoshopcafe.com/hidden-photographic-toning-presets-photoshop-color-grade-photoshop-gradient-maps/"
---

# 黑白调整的分色灰阶与渐变映射着色

**黑白** 调整利用原始色相区分亮度相近的区域。保留 RGB 原图，才能分别控制六组颜色滑块。

1. 选 `图层 > 新建调整图层 > 黑白`。在 **属性** 用目标调整工具在图中拖动，向左压暗取样色，向右提亮。
2. 要拉开冷暖色的灰阶，试 **蓝色 5、青色 30、黄色 75、红色 55**。渐变出现色带时缩小相邻色段滑块的差距。
3. 在黑白层上加 **曲线** 调整整体反差。输入/输出可试 **60 → 52、190 → 200**，固定黑白端点。

![通道配比，原始色相，黑白灰阶，双色调](./assets/diagram.svg)

4. 选 `图层 > 新建调整图层 > 渐变映射`。单击渐变条，下方色标 **0%** 设 **#162539**，**100%** 设 **#FFE9C9**。
5. 用 **颜色** 模式、**不透明度 20–35%**，给冷调画面加暖高光。隐藏这一层即可得到中性黑白。

![图层顺序，渐变映射，曲线，黑白](./assets/settings.svg)

![黑白风光插画前后对比](./assets/before-after.png)
