---
name: powerpoint-text-box-fit
title: "文本框自动调整、内部边距与分栏"
description: "选择溢出时调整文字、调整框体或都不调整，并计算可用栏宽。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [设置形状格式, 文本框, 自动调整, 分栏, 自动换行]
sources:
  - title: "Set text direction and position in a shape or text box in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/training/set-text-direction-and-position-in-a-shape-or-text-box-in-powerpoint"
  - title: "Text Box Autofit Options in PowerPoint 2016 for Mac | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/textandfonts/2016-mac/text-box-autofit-options.html"
  - title: "Change text alignment, indentation, and spacing in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/change-text-alignment-indentation-and-spacing-in-powerpoint"
---

# 文本框自动调整、内部边距与分栏

右键单击文本框边框，打开`设置形状格式 > 文本选项 > 文本框`。启用**形状中的文字自动换行**，按可用宽度换行。

1. **不自动调整**固定框体和字号，文字可溢出。**溢出时缩排文字**在内容放不下时缩小字号。

2. **根据文字调整形状大小**让框体随内容变化。启用换行后，横排文本框通常纵向增长。**垂直对齐方式**控制顶端、居中或底端对齐。

![不自动调整 (溢出)，缩小文字 (固定框体)，两栏 (栏间距 g)](./assets/text-box-fit.svg)

3. 输入四边内部边距，控制文字与边框的距离。段落缩进在这个区域内进一步移动特定行。

4. 用**分栏**或`开始 > 段落 > 分栏 > 更多分栏`。栏数为 n、间距为 g 时，栏宽 =（框宽 − 左右边距之和 − (n−1)g）÷ n。文字在栏间连续流动。
