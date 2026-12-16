---
name: illustrator-circular-type
title: "路径文字：括号定位、翻转与基线对齐"
description: "路径文字通过起点、终点和中间括号控制开放或闭合路径上的排字范围与阅读方向。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [路径文字, 中间括号, 基线偏移, 对齐]
sources:
  - title: "创建路径文字"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/edit-format-text/create-type-on-a-path.html"
  - title: "移动或翻转文本"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/edit-format-text/move-or-flip-text-on-paths.html"
  - title: "调整路径上的文本对齐方式和间距"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/edit-format-text/adjust-text-alignment-and-spacing-on-paths.html"
---

# 路径文字：括号定位、翻转与基线对齐

路径转为文字后会失去填充和描边。需要保留轮廓或独立定位另一行文字时，先复制路径。

1. **添加文字**　按 **Cmd+C**、**Cmd+F**（Windows **Ctrl+C**、**Ctrl+F**）原位复制到前面。长按工具栏中的**文字工具**（**T**），选**路径文字工具**，单击路径后输入文字。
2. **限定范围**　按 **V** 选中路径。出现红色加号表示文字溢出，拖开首尾括号可增加排字空间。将段落居中，文字会分布在中间括号两侧。

![两行文字独立定位 · 上行中心对准十二点 · 下行中心对准六点](./assets/setup.svg)

3. **移动或翻转**　按住 **Cmd**（Windows **Ctrl**）沿路径拖动中间括号可移动文字。将中间括号拖过路径可把文字翻到另一侧。
4. **对齐**　在 `文字 > 路径文字 > 路径文字选项` 的**与路径对齐**中选**基线**、**字母上缘**、**字母下缘**或**居中**。居中取字母上缘与下缘的中点。
5. **偏移**　在 `窗口 > 文字 > 字符` 调整**基线偏移**，可横跨路径移动字形并保持朝向。曲线处字符拥挤时，调整路径文字选项中的**间距**。

![让下行的中间括号跨过路径 · 翻转前 · 上下两行均正向可读](./assets/result.svg)
