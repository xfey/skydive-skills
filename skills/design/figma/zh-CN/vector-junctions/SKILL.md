---
name: figma-vector-junctions
title: "矢量网络的分支节点、Bend 手柄与分区填色"
description: "在共享节点上连接多段路径，调整贝塞尔曲线连续性，对闭合区域分别填色。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [矢量网络, 钢笔, 弯曲工具, 区域填色]
sources:
  - title: "Vector networks"
    url: "https://help.figma.com/hc/en-us/articles/360040450213-Vector-networks"
  - title: "Edit vector layers"
    url: "https://help.figma.com/hc/en-us/articles/360039957634-Edit-vector-layers"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 矢量网络的分支节点、Bend 手柄与分区填色

矢量网络允许一个节点连接两条以上线段。移动共享节点会同时调整所有相连线段。

- 选矢量层按 **Enter** 进入矢量编辑。用 **Pen**（**P**）点已有节点，再连接到同一网络中的另一节点。

- 连接闭合路径上两个不相邻的节点，可分割内部区域。另一图层上的线段即使位置重合，也无法分区。若要在同一个矢量层里连接不同路径，先复制各层，选中副本后用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Flatten** 拼合。

- 在次级工具栏选 **Bend**，点节点或线段后调手柄。方向决定切线，长度影响弯曲程度。

![端点各连三段，网络内部被分为两个区域](./assets/vector-junctions.svg)

- 在 **Mirroring** 中，**No mirroring** 独立调整两侧，**Mirror angle** 保持共线，**Mirror angle and length** 同时保持等长。

- 选 **Paint**，点高亮区域填色。相邻区域一起高亮时，检查是否有断点或分属不同矢量层。按 **Enter** 结束。
