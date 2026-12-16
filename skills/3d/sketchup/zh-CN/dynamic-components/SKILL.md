---
name: sketchup-dynamic-components
title: "动态组件选项与属性公式"
description: "开放可配置参数，用公式排列重复子组件并测试单击动作。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动态组件", "组件选项", "组件属性", "Copies"]
sources:
  - title: "SketchUp · Interacting with Dynamic Components"
    url: "https://help.sketchup.com/zh-cn/sketchup/interacting-dynamic-components"
  - title: "SketchUp · Adding Attributes"
    url: "https://help.sketchup.com/zh-cn/sketchup/adding-attributes"
  - title: "SketchUp · Making Attribute Values End-User Configurable"
    url: "https://help.sketchup.com/zh-cn/sketchup/making-attribute-values-end-user-configurable"
  - title: "SketchUp · Repeating a Sub-Component Within a Dynamic Component (1 Dimension)"
    url: "https://help.sketchup.com/zh-cn/sketchup/repeating-sub-component-within-dynamic-component-1-dimension"
---

# 动态组件选项与属性公式

选中动态组件 → **窗口 → 组件选项**。修改作者开放的控件后单击**应用**。**工具 → 交互**（互动）执行所点部件的 **OnClick** 动作。

- 制作时打开**窗口 → 组件属性**，展开父子行，在目标行**添加属性**。**LenX** 表示该组件沿局部红轴的长度。

- 在嵌套组件上把 **Copies** 设为 `3`，即在原件之外新增三个实例。将 **X** 设为 `=COPY*LenX`，沿父级 X 方向紧邻排列四个实例。

![Copies = 3  ·  COPY 从 0 开始 · 步距 = LenX + Gap](./assets/controls.svg)

- **COPY** 从 0 开始。轴向一致且父级有自定义长度 **Gap** 时，`=COPY*(LenX+Parent!Gap)` 会留出该净距。若各副本坐标相同，就会重叠。

- 在属性详情中设置**用户可在文本框中编辑**或**用户可从列表中选择**。为列表分别填写显示标签与实际值。应用后到组件选项测试。
