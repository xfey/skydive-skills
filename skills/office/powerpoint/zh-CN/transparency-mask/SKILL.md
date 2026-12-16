---
name: powerpoint-transparency-mask
title: "图片透明度与渐变蒙版"
description: "整体淡化位图、将单色设为透明，或在纯色背景上模拟定向渐隐。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [透明度, 渐变填充, 渐变光圈, 图片或纹理填充]
sources:
  - title: "使图片变透明 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/graphics-visuals/make-a-picture-transparent"
  - title: "Gradient Stops in PowerPoint 2016 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/fillslinesandeffects/2016/gradient-stops.html"
  - title: "PPT中渐变的运用教程 - 优品PPT"
    url: "https://www.ypppt.com/article/2017/4090.html"
---

# 图片透明度与渐变蒙版

打开`图片格式 > 透明度 > 图片透明度选项`。0% 完全不透明，100% 仅显示下层对象。此值作用于整张图片。

1. 只去除一种纯色时，用`图片格式 > 颜色 > 设置透明色`单击像素。相近色和抗锯齿边缘可能残留。

2. 要做异形蒙版，画一个闭合形状，打开`设置形状格式 > 填充 > 图片或纹理填充 > 插入`。在此调**透明度**，用**编辑顶点**改轮廓。

![不透明 (0%)，透明度 (50%)，线性覆盖层 (100% → 0%)](./assets/transparency-mask.svg)

3. 要做渐隐，在图片上覆盖无轮廓矩形。选择**渐变填充 > 线性**，保留位置为 0% 和 100% 的两个渐变光圈，颜色都设为幻灯片背景色。

4. 清晰端的光圈透明度设为 100%，遮挡端设为 0%。改变**方向**可反转渐隐。覆盖层会遮住下方细节，导出时也会一起保留。
