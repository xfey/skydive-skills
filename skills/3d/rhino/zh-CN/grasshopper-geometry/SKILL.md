---
name: rhino-grasshopper-geometry
title: "Grasshopper 几何引用、预览模式与烘焙"
description: "区分来自 Rhino 的引用、运算预览和烘焙后的文件物件。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Grasshopper", "引用", "预览", "烘焙"]
sources:
  - title: "McNeel · Rhino 8 · Grasshopper"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/grasshopper.htm"
---

# Grasshopper 几何引用、预览模式与烘焙

用**工具 → Grasshopper** `_Grasshopper` 打开编辑器。画布连线由组件右侧输出端接到下一组件左侧输入端。

- 在 **Params → Geometry → Curve** 放置曲线参数。右击用 **Set one Curve** 或 **Set Multiple Curves** 引用 Rhino 曲线。在 Rhino 编辑原线会更新下游组件。

- 接入曲线运算组件，用 **Number Slider** 数值滑杆调参。双击滑杆可设范围和取整方式。把 **Panel** 面板接到输出可读数值。

![Grasshopper 几何引用、预览模式与烘焙 · 引用 / 预览 / 烘焙](./assets/controls.svg)

- 工具列可切换关闭预览、线框预览与着色预览。右击组件切换 **Preview** 可隐藏中间几何。停用 **Solver** 会暂停重新计算。

- 右击几何输出端或组件，选 **Bake** 并指定 Rhino 图层。烘焙结果独立存在，再次烘焙会新增一份。查看结果时可隐藏实时预览。
