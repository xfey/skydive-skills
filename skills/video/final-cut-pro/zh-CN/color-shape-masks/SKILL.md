---
name: final-cut-pro-color-shape-masks
title: "颜色蒙版与形状蒙版取交集"
description: "把一项校正中的颜色选区限制在指定空间区域。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["颜色蒙版", "形状蒙版", "交集"]
sources:
  - title: "Apple · 添加颜色蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver40b008a7/mac"
  - title: "Apple · 编辑颜色蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vera699eacc8/mac"
  - title: "Apple · 将形状蒙版添加到颜色蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verfc8a54d6/mac"
---

# 颜色蒙版与形状蒙版取交集

颜色蒙版按颜色筛选像素，形状蒙版排除画面其他位置的同色区域。

1. 按 **⌘6** 添加校正。在该校正的蒙版菜单中选“添加颜色蒙版”。在检视器中用滴管拖出较小的颜色样本。

2. 按住 **⇧** 拖移增加颜色范围，按住 **⌥** 拖移减去误选颜色。从“显示蒙版”菜单选取“黑白”，再点按“显示蒙版”查看遮罩。

![只保留重合像素，颜色蒙版、形状蒙版、交集](./assets/diagram.svg)

3. 在同一校正中添加形状蒙版。列表中上方的形状蒙版用“加”，颜色蒙版用“交集”。

4. 移动中心并缩放形状。调整内外轮廓间距改变羽化。白色全选，黑色排除，灰色部分选中。

5. 关闭蒙版显示，调整内部颜色。边界移动时单独为形状控制设置关键帧，与色彩校正分开调整。
