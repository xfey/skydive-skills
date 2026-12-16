---
name: sketchup-model-annotations
title: "SketchUp 文字、引线与关联尺寸"
description: "区分屏幕说明、关联模型的尺寸与立体文字几何体。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["文字", "引线", "三维文字", "尺寸"]
sources:
  - title: "SketchUp · Adding Text, Labels, and Dimensions to a Model"
    url: "https://help.sketchup.com/zh-cn/sketchup/adding-text-labels-and-dimensions-model"
  - title: "SketchUp · Managing Units of Measurement"
    url: "https://help.sketchup.com/zh-cn/managing-units-measurement"
  - title: "SketchUp · Inspecting an Entity"
    url: "https://help.sketchup.com/zh-cn/sketchup/inspecting-entity"
---

# SketchUp 文字、引线与关联尺寸

**工具 → 文字**在单击空白处时创建屏幕文字。输入内容后单击外部结束。环绕观察时文字仍在屏幕原位置。

- 在实体上起笔可创建引线。移向外侧，单击放置文字，接受或改写建议值。视角改变时箭头跟随附着点。

- **工具 → 尺寸**可量取两个端点或一条边。向外拉出尺寸线并单击。选择圆或圆弧可标注直径或半径。

![引线  ·  模型锚点 · 尺寸  ·  关联端点](./assets/controls.svg)

- 关联尺寸随参考点移动自动更新。**窗口 → 模型信息 → 单位**控制读数精度。通过**实体信息**修改选中尺寸的字体或端点样式。

- 在**模型信息 → 尺寸**中设置新尺寸的默认样式。用**选择所有尺寸 → 更新选定尺寸**将其应用到已有标注。

- **工具 → 三维文字**创建几何体。设置高度，启用**填充**生成面，勾选**拉伸**并指定深度，再点**放置**。取消填充只保留轮廓边线。
