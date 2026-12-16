---
name: affinity-designer-contour-offset
title: "实时轮廓偏移与端头"
description: "独立于笔画粗细向内收缩或向外扩展轮廓。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["内缩", "原始", "外扩", "轮廓工具", "烘焙外观"]
sources:
  - title: "Affinity Designer 2 · 轮廓工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_contour.html"
  - title: "Affinity Designer 2 · 绘制曲线和形状轮廓"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/CurvesShapes/contouringShapes.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 实时轮廓偏移与端头

独立于笔画粗细向内收缩或向外扩展轮廓。

1. 用**轮廓工具 (O)** 选择形状或曲线。左拖收缩，右拖扩展，也可输入**半径**。笔画沿新边界移动，宽度保持不变。

2. 在**轮廓类型**选择圆角、削平或尖角连接。使用**斜角**限制时，若尖端延长距离超过指定半径倍数，就会截平。

![实时轮廓偏移与端头 · 内缩 · 原始 · 外扩](./assets/controls.svg)

3. 开放路径可在**头部**选择**圆头**、**方形头**或**无盖**。**填充 > 自动关闭**沿用源路径的开闭状态，**强制打开**与**强制闭合**则覆盖内部处理方式。

4. 按 **O** 返回修改偏移，或按 **A** 编辑底层曲线。**烘焙外观**把实时轮廓替换为可编辑曲线，之后无法再调整原半径。
