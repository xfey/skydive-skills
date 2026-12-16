---
name: blender-grease-pencil-line-art
title: "蜡笔线条画的边类型、遮挡层级与烘焙"
description: "按摄像机提取轮廓与折痕，控制遮挡层级，烘焙为可编辑笔画。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["蜡笔", "线条画", "轮廓", "遮挡", "非真实感渲染"]
sources:
  - title: "Blender 4.5 · 线条画修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/grease_pencil/modifiers/generate/line_art.html"
---

# 蜡笔线条画的边类型、遮挡层级与烘焙

活动摄像机决定轮廓可见性，修改器的源决定哪些几何生成笔画。

- 用活动摄像机构图。物体模式选中网格，按 **Shift+A → 蜡笔 → 物体线条画** 创建笔画物体。

- 选中新蜡笔物体，在 **修改器 → 线条画** 确认 **源类型 → 物体**、原网格、目标图层与笔画材质。

- 先在 **边类型** 只留 **轮廓**。再开 **折痕**，阈值试 **110°**，保留直角折线并过滤平缓的倒角接缝。

![线条类型 · 仅轮廓 · 轮廓与折痕](./assets/setup-ink.svg)

- 在 **遮挡** 关闭范围，层级设 **0** 提取可见线。**1** 只取被一层表面挡住的线，可另做技术示意层。

- 要同时显示隐线，复制修改器，在第二个启用 **使用缓存**，改到另一图层和较浅笔画材质，层级设 1，首个保留 0。

- 场景范围设为镜头帧段，点 **烘焙线条画**。烘焙后修改器自动停用。手绘修正放在另一个物体，清除烘焙可能一并移除对应帧的笔画。

![线条可见性 · 层级 0 · 可见 · 层级 1 · 一层遮挡](./assets/result-occlusion.svg)
