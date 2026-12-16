---
name: after-effects-radial-trim-paths
title: "形状图层：修剪路径与中继器动画"
description: "控制路径可见区间，通过逐次平移、旋转和缩放排列副本。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [形状图层, 修剪路径, 中继器, 副本变换, 描边, MG动画]
sources:
  - title: "形状图层的绘画和路径操作、形状属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/drawing-painting-and-paths/shapes-and-shape-attributes/shape-attributes-paint-operations-path.html"
---

# 形状图层：修剪路径与中继器动画

修剪路径控制路径的可见区间。中继器复制上方元素，并对每个副本逐次累加变换。

1. 在形状图层 **内容** 中选路径组，点 **添加 > 修剪路径**。开放路径设 **填充 > 无** 并启用 **描边**。运算作用于组内排在它上方的路径。

2. 将 **结束** 从 **0%** 动画到 **100%** 使路径显现，**开始** 同向变化使路径收回。两者各用 8 帧线性过渡，开始延后 4 帧，重叠时段就会显示半条路径。**偏移** 同时移动两个边界，每 **360°** 对应一整条路径。

![开始与结束的错帧控制可见路径长度](./assets/trim.svg)

3. 在 **修剪多个形状** 中选 **同时** 可并行修剪各路径，选 **单独** 则按顺序修剪。在该组下方 **添加 > 中继器**，复制修剪后的结果。

4. 设置 **副本** 并展开 **变换: 中继器 1**。直线排列时将 **位置** 设为相邻副本的位移，**旋转** 设为 **0°**。**缩放** 低于或高于 **100%** 时副本逐次缩小或放大。

5. 环形排列时让源路径偏离中继器锚点，设 **位置 0, 0**，**旋转 = 360° ÷ 副本数**。例如 12 个副本用 **30°**。移动中继器锚点可改变旋转中心。

![运算顺序与 12 个副本间的 30° 旋转增量](./assets/repeater.svg)
