---
name: rhino-annotation-print
title: "注解比例、尺寸标注与打印线宽"
description: "统一不同比例子视图中的文字大小，预览打印线条。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["DocumentProperties", "Dim", "DimAligned", "PrintDisplay", "Print", "注解样式", "打印线宽", "缩放比"]
sources:
  - title: "McNeel · Rhino 8 · 注解属性"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/documentproperties/annotation.htm"
  - title: "McNeel · Rhino 8 · Dim"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/dimension_commands.htm"
  - title: "McNeel · Rhino 8 · PrintDisplay"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/printdisplay.htm"
  - title: "McNeel · Rhino 8 · Print"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/print.htm"
---

# 注解比例、尺寸标注与打印线宽

在**文件 → 属性 → 注解样式** `_DocumentProperties` 设置当前样式，指定纸面文字高度、箭头大小、单位和精度。

- **启用模型空间缩放**让模型视窗中的注解尺寸乘以缩放比。单位一致时，高度 2.5 乘模型空间缩放比 50，显示高度为 125 个模型单位。

- **启用图纸配置空间缩放**使不同比例子视图中的文字和箭头保持相同纸面尺寸。打开 DWG 或 DXF 会关闭此项。

![注解比例、尺寸标注与打印线宽 · 模型 / 图纸配置 / 打印预览](./assets/controls.svg)

- 用**直线尺寸标注** `_Dim` 标水平或垂直距离，**对齐尺寸标注** `_DimAligned` 标两点方向距离。**连续标注**共用上个终点，**基线**共用起点。

- **打印预览** `_PrintDisplay` 可在显示颜色与打印颜色之间切换并显示打印线宽。用**打印** `_Print`（⌘+P，Windows 用 Ctrl+P）按 1∶1 输出图纸。线稿用向量输出，着色图像用点阵输出。
