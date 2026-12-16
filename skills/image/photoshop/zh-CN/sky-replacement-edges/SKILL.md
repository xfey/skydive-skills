---
name: photoshop-sky-replacement-edges
title: "天空替换的边缘细化与前景光色匹配"
description: "在天空替换对话框中分别控制边界位置、边缘照明和前景色彩适应。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [天空替换, 天空画笔, 边缘照明, 光晕]
sources:
  - title: "在 Photoshop 中使用天空替换功能替换图像中的天空 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/artistic-stylize-filters/replace-the-sky-in-images.html"
  - title: "Sky Replacement in Photoshop- fixing edges with Sky Brush - PhotoshopCAFE"
    url: "https://photoshopcafe.com/sky-replacement-in-photoshop-fixing-edges-with-sky-brush/"
---

# 天空替换的边缘细化与前景光色匹配

先匹配光向再调蒙版。新旧天空的亮度差越大，边缘残留像素越显眼。

1. 选 `编辑 > 天空替换`，或按 **Cmd+F**（Windows **Ctrl+F**）搜索 `天空替换`。用 **翻转** 匹配光向，用 **天空移动工具** 调地平线，用 **缩放** 调整天空大小。
2. 在 **100%** 视图用 **移动边缘** 改变边界位置。**渐隐边缘** 控制过渡宽度，轮廓清晰时减小该值。
3. 用 **天空画笔工具** 的加号补选天空，减号还原前景。逐步提高 **边缘照明** 恢复细边对比度，减轻光晕。

![天际线局部，原天空，残留亮边，修正后](./assets/diagram.svg)

4. 先调天空 **亮度** 和 **色温**。再用 **前景照明** 调对比，用 **颜色调整** 控制前景染上多少天光。
5. **输出到 > 新建图层** 保留可编辑的蒙版与调整层。**复制图层** 输出合并后的副本。

![边缘控制，分界线，过渡区，细枝](./assets/settings.svg)

![天空替换插画前后对比](./assets/before-after.png)
