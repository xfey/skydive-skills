---
name: after-effects-type-3d-flip
title: "逐字符 3D 变换与选择器偏移"
description: "设置字符支点、旋转和纵深，用范围偏移控制三维变换的作用位置。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["逐字 3D 化", "范围选择器", "偏移", "翻转"]
sources:
  - title: "在 After Effects 中制作文本动画"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animating-text/text-animation-examples/examples-resources-text-animation.html"
  - title: "在 After Effects 中制作文本动画"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animating-text/text-animation/animating-text.html"
---

# 逐字符 3D 变换与选择器偏移

让窄选区扫过整行，文字在选区离开后回到原位。

1. 选择文本层，执行 `动画 > 动画文本 > 启用每字符 3D`。在 **文本 > 更多选项** 把 **锚点分组** 设为 **字符**，使各字符独立旋转。

2. 选 **动画 > 位置**，设为 **0, 0, −120**。在该动画制作器选 **添加 > 属性 > 旋转**，将 **X 旋转** 设为 **65°**。

![选区宽度 20%、偏移 −20%、偏移 40%、偏移 100%](./assets/diagram.svg)

3. 展开 **范围选择器 1**，设 **开始 0%、结束 20%**。在 **高级** 选 **形状 > 三角形**，让影响在选区内先增后减。

4. 给 **偏移** 做两秒线性动画，从 **−20%** 到 **100%**。首尾两帧的选区都在文字外。

5. 按 **R**，把整个文本层绕 Y 轴转 **−20°**，让纵深更明显。要让更多字同时翻动，将结束改为 40%，初始偏移同步改为 −40%。
