---
name: sketch-symbol-overrides
title: "实例覆盖与源组件权限"
description: "替换嵌套组件、文字、图片和样式，限制实例可用的覆盖字段。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["覆盖", "文本样式", "图层样式", "嵌套组件", "数据"]
sources:
  - title: "Overrides"
    url: "https://www.sketch.com/docs/components-and-styles/overrides/"
  - title: "Components"
    url: "https://www.sketch.com/docs/components-and-styles/components/"
  - title: "Data"
    url: "https://www.sketch.com/docs/designing/data/"
---

# 实例覆盖与源组件权限

选 Symbol 实例（2026.4 起称 **Component**），查看 **Inspector → Selection**。悬停一行高亮受影响的层，按 **⌘** 点子层可缩小范围。

- 输入文字覆盖值，清空可恢复源文字。在 **Images** 将文件拖到缩略图或点 **Choose Image…**。用 **Data** 图标填入样本文字或图片。

- 在 **Components** 替换嵌套实例。点旁边的展开箭头进入其内部覆盖项。**⇧⌘H** 切换所选子层的可见性。

![单个实例替换图标与标签，源组件保持原样](./assets/symbol-overrides.svg)

- 在 **Text Attributes** 或 **Layer Styles** 切换共享样式。要局部改字重、颜色或对齐，先选具体文字层。

- 按住 **⌥** 显示逐行的 **Reset Overrides**。点 **Selection** 旁的重置按钮会清除选区全部覆盖。

- 在源组件点齿轮进入 **Component Settings → Overrides**。取消勾选可隐藏并锁定相应字段，关闭 **Allow overrides** 可全部禁用。变体用 **Variant Settings**。
