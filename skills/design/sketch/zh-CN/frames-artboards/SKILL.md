---
name: sketch-frames-artboards
title: "框架、旧版画板与裁切"
description: "区分绘制和包裹生成的框架，控制溢出并独立调整可视区域。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["框架", "画板", "裁切内容", "适应内容"]
sources:
  - title: "Frames"
    url: "https://www.sketch.com/docs/designing/frames/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
  - title: "Athens (2025.1)"
    url: "https://www.sketch.com/changelog/athens/"
---

# 框架、旧版画板与裁切

旧版 Sketch 的画板（Artboard）在 Athens（2025.1）起的布局体系中对应顶层框架。用 **Insert → Frame**（F）建屏幕，内部还能嵌套框架和堆栈。

- 拖绘框架或从检查器选模板。手绘顶层框架默认白色填充，并开启 **Clip contents**。

- 已有图层用 **Arrange → Group as Frame**（⌘F）包裹。新框架没有填充，开启 **Clip contents** 可隐藏超出边界的部分。

![内层框架裁切溢出部分，外层框架尺寸不变](./assets/frames-artboards.svg)

- 嵌套框架各有本地坐标。选中子层，其 X、Y 从最近的框架起算。新绘内框默认蓝色填充，可按 **⇧F** 切换。

- 双击边缘让单轴贴合内容，双击角点或选 **Layer → Size to Fit**（⇧⌘F）同时贴合两轴。普通拖动会遵循子层固定边和尺寸设置。

- 缩放框架边界时按住 **⌘**，子层尺寸不变。在 **Layer → Edit**（⌘Return）中用方向键移动框架，内容停在原位。
