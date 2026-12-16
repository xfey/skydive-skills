---
name: sketch-boolean-shapes
title: "可编辑布尔运算与路径拼合"
description: "按重叠区域选择运算，调整子形状层序，再将组合结果固化为路径。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["并集", "相减", "交集", "差集", "拼合"]
sources:
  - title: "Boolean operations"
    url: "https://www.sketch.com/docs/designing/shapes/boolean-operations/"
  - title: "Editing shapes"
    url: "https://www.sketch.com/docs/designing/shapes/editing-shapes/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 可编辑布尔运算与路径拼合

选重叠形状，在**工具栏**选布尔运算。在 **Layer List** 展开组合形状可继续编辑各个原形。

- **Union**（⌥⌘U）保留全部覆盖区域。**Subtract**（⌥⌘S）用上层切掉下层，交换层序可反转相减方向。

- **Intersect**（⌥⌘I）只保留重叠部分。对两个形状用 **Difference**（⌥⌘X）则保留两侧并挖空重叠区。

![右圆在上、左圆在下时的四种布尔结果](./assets/boolean-shapes.svg)

- 点图层列表中子形状的运算图标可改运算。**Add**（⌥⌘A）只汇集路径，不做布尔计算，适合开放路径。

- 对结果设置 **Corners** 调整外缘。双击展开后的子形状可改自身锚点。按 **⇧⌘H** 可观察隐藏该形状后的结果。

- 用 **Layer → Combine → Flatten** 把结果固化成路径。后续仍需调整原形时，先按 **⌘D** 保留副本。
