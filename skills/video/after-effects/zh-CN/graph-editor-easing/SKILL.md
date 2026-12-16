---
name: after-effects-graph-editor-easing
title: "图表编辑器：速度图表与值图表缓动控制"
description: "设置传入和传出速度，调整影响手柄，在值图表中识别越界回摆。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [图表编辑器, 缓动, 关键帧速度, 速度图表, 值图表, 动画曲线]
sources:
  - title: "在 After Effects 中应用和控制速度变化"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/speed-between-keyframes/speed.html"
  - title: "Adobe After Effects 中的动画基础知识"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/animation-basics/animation-basics.html"
  - title: "School of Motion • Tutorial: Intro to the Graph Editor in After Effects"
    url: "https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects"
---

# 图表编辑器：速度图表与值图表缓动控制

速度图表显示变化速率，值图表显示属性值随时间的变化。选择 **旋转（R）** 等单值属性即可对照两种视图。

1. 选中至少两个关键帧，按 **F9** 执行 `动画 > 关键帧助手 > 缓动`，两侧速度归零，影响设为 **33.33%**。**Shift+F9** 仅对传入一侧应用缓动。

2. 按 **Shift+F3** 切换 **图表编辑器**，在 **图表类型和选项** 中选 **编辑速度图表**。上下拖动手柄改变速度，水平拖动改变影响范围。

3. 选中一个关键帧按 **Shift+Cmd+K**（Windows **Shift+Ctrl+K**）打开 **关键帧速度**。两端速度为零时，可试首帧 **传出速度** 的 **影响 20%**、下一帧 **传入速度** 的 **影响 65%**，使速度峰值提前。

![加大末帧影响后，速度峰值向前移动](./assets/speed.svg)

4. 切到 **编辑值图表** 并打开 **显示参考图表**。切线越陡，数值变化越快。水平切线表示瞬时速度为零。

5. 数值越过目标后回摆时，将传入手柄拉到与关键帧等高，或把传入速度设为 **0**。水平移动关键帧可以改变时长并保持端点值。

![值图表中水平收尾与越过目标后回摆的曲线对照](./assets/value.svg)
