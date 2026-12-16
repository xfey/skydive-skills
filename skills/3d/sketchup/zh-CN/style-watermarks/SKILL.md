---
name: sketchup-style-watermarks
title: "水印位置与样式更新"
description: "把图像放在模型前后，并决定哪些场景共享修改后的样式。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["水印", "叠加", "更新样式", "样式警告"]
sources:
  - title: "SketchUp · Watermarking a Model"
    url: "https://help.sketchup.com/zh-cn/sketchup/watermarking-model"
  - title: "SketchUp · Creating and Editing a Style"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-and-editing-style"
  - title: "SketchUp · 创建场景"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-scenes"
---

# 水印位置与样式更新

**样式 → 编辑 → 水印设置 → 添加水印**载入图像。启用**显示水印**并为每项命名，以区分多个图层。

- **背景**置于几何体之后，**叠加**置于前方。**创建遮罩**让白色透明、黑色区域使用背景色。**混合**控制显现程度。

- **拉伸**适配画幅，**平铺**重复图像，**定位**固定单张图像。点**完成**。改变视口宽高比可查看锚定效果。

![背景  ·  模型后方 · 叠加  ·  模型前方](./assets/controls.svg)

- **用更改更新样式**会改写模型内样式，所有引用它的场景都会受影响。**创建新样式**保留旧版并另存变体。

- 添加或更新场景时若出现**样式警告**，可新建样式保留独立设置、更新选中样式以共享更改，或放弃未保存的样式编辑。

- 需恢复水印的场景要勾选**样式和雾效**。仅改变相机时，水印仍锚定在画面上。
