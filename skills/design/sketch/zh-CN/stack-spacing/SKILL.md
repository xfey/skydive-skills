---
name: sketch-stack-spacing
title: "堆栈方向、内边距与间距"
description: "设置堆栈排列方向、重叠与自动间距，联动或独立调整各边内边距。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["堆栈布局", "内边距", "间距", "两端对齐"]
sources:
  - title: "Stack Layout"
    url: "https://www.sketch.com/docs/designing/stack-layout/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 堆栈方向、内边距与间距

选中图层后用 **Arrange → Stack → Add Stack Layout**（⌘L 或 ⇧S）创建堆栈。选中框架也可点 **Inspector → Layout → Add Stack Layout**。

- 在 **Inspector → Stack** 将 **Direction** 设为水平成行、垂直成列。用交叉轴对齐控制垂直于排列方向的位置。

- **Spacing** 是相邻项间距，负值会重叠。拖动项目到同级项上方可交换位置。附加设置里的 **Include borders in layout** 可把居中或外侧描边计入间距。

![水平堆栈两端的内边距与项目间距](./assets/stack-spacing.svg)

- 选 **Space Between** 后间距变成 **Auto**。内宽 200 点、三个项目各宽 40 时，两处间距各为 (200 − 120) ÷ 2 = 40。

- 用 **Toggle individual padding** 展开四边。双字段模式下 **Pair padding values** 联动两轴。悬停拖动内边距手柄可同时改变关联边。

- **Arrange → Stack → Remove Stack Layout**（⌥⌘L）保留框架和图层。原先用了 **Last on Top** 时，重叠项目的前后次序可能改变。
