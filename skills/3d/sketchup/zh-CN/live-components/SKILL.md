---
name: sketchup-live-components
title: "实时组件与配置范围"
description: "预览 3D Warehouse 可配置几何体，在调整定义前分离变体。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["实时组件", "3D Warehouse", "配置", "创建唯一"]
sources:
  - title: "SketchUp · SketchUp Live Components"
    url: "https://help.sketchup.com/zh-cn/sketchup-live-components"
  - title: "SketchUp · Changing a Single Component Instance"
    url: "https://help.sketchup.com/zh-cn/sketchup/changing-single-component-instance"
  - title: "SketchUp · Interacting with Dynamic Components"
    url: "https://help.sketchup.com/zh-cn/sketchup/interacting-dynamic-components"
  - title: "SketchUp · Accessing 3D Warehouse"
    url: "https://help.sketchup.com/zh-cn/3d-warehouse/accessing-3d-warehouse"
---

# 实时组件与配置范围

从**开始工具栏 → 3D Warehouse** 打开模型库，筛选 **Live Components（实时组件）**。在模型页选**配置**打开交互预览。

- 修改可用尺寸、选项或滑块。环绕预览查看哪些部件随参数重新生成，再下载并放置已配置的组件。

- 在 SketchUp 右键**配置实时组件**，或双击实例。可调控件由组件作者发布，各组件的选项有所不同。

![配置  ·  共享宽度 · 创建唯一  ·  独立变体](./assets/controls.svg)

- 配置会修改定义并影响所有实例。要保留原配置，先右键副本**创建唯一**，再修改参数。

- 外部**缩放**改变已放置实例的变换。配置中的尺寸会重新生成内部几何体，可能同时改变数量、间距和大小。

- 若对象是**动态组件**，使用**窗口 → 组件选项**和**工具 → 交互**（互动），这些控件对应动态组件扩展提供的属性与单击动作。
