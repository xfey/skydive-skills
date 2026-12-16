---
name: sketchup-face-styles
title: "面样式与环境光遮蔽"
description: "选择检查或表现模式，控制接触阴影的扩散范围。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["面样式", "X 光透视", "环境光遮蔽", "单色"]
sources:
  - title: "SketchUp · Face Styles"
    url: "https://help.sketchup.com/zh-cn/face-style"
  - title: "SketchUp · Creating and Editing a Style"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-and-editing-style"
  - title: "SketchUp · Edge Styles"
    url: "https://help.sketchup.com/zh-cn/sketchup/edge-styles"
---

# 面样式与环境光遮蔽

**视图 → 面样式**切换面显示方式。**线框**只显示线条，**消隐**显示不着色的不透明面，挡住后方几何体。

- **着色**显示材质颜色，**材质贴图**加入图像纹理，**单色**用样式的正反面颜色替代材质，便于找出反面。

- **X 射线**（X 光透视）让面呈半透明，便于选取被挡对象。判断真实材质透明度时关闭它。**后边线**（`K`）可在不透明面上显示内部虚线。

![接触距离小 · 遮蔽范围大](./assets/controls.svg)

- **样式 → 编辑 → 面设置 → 环境光遮蔽**（2024 起，新图形引擎）在接触与凹陷处增加阴影，不依赖地理太阳方向。

- 增大**距离**让阴影向角落外扩展。**强度**控制深浅，颜色控件可调整色调。距离过大可能使狭窄凹槽整体变暗。

- 支持**距离乘数**时，调高可让远景保留遮蔽效果。在保存的机位观察，并更新样式保存设置。
