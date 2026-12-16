---
name: illustrator-circular-type
title: "让圆形徽章的上下弧文字都正向可读"
description: "用两条同心文字路径、中间括号和基线偏移平衡徽章上下两行字。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [路径文字, 徽章, 基线偏移, 环形排版]
sources:
  - title: "创建路径文字"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/edit-format-text/create-type-on-a-path.html"
  - title: "移动或翻转文本"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/edit-format-text/move-or-flip-text-on-paths.html"
  - title: "调整路径上的文本对齐方式和间距"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/edit-format-text/adjust-text-alignment-and-spacing-on-paths.html"
---

# 让圆形徽章的上下弧文字都正向可读

上下两行各占一个圆，调整底部文字时不影响上半圈。

1. 保留单独的圆形边框。按 **Cmd+C**（Windows **Ctrl+C**）复制圆，按两次 **Cmd+F**（Windows **Ctrl+F**）贴在前面。在**图层**中锁定原边框。
2. 长按**文字工具（T）**选**路径文字工具**，单击一份圆。输入上行文字，设段落居中，再按 **V** 显示三个括号。

![两行文字独立定位，上行中心对准十二点，下行中心对准六点](./assets/setup.svg)

3. 按住 **Cmd**（Windows **Ctrl**）沿圆周把中间括号拖到十二点方向。若出现红色溢出标记，拉开首尾括号。
4. 在另一份圆上输入下行文字，将中心移到六点方向。把中间括号拖过路径，翻转成正向可读的文字。
5. 两行分别选 `文字 > 路径文字 > 路径文字选项`，设**对齐路径 > 居中**。到 `窗口 > 文字 > 字符` 微调下行的**基线偏移**。

![让下行的中间括号跨过路径，翻转前，上下两行均正向可读](./assets/result.svg)
