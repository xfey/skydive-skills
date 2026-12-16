---
name: cinema-4d-tracer-modes
title: "追踪路径、连接模式与拖尾长度"
description: "追踪对象既能累积历史位置，也能在当前帧将多个位置连成样条。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["追踪路径", "连接所有对象", "连接元素"]
sources:
  - title: "Cinema 4D 2026 · Tracer · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_TRACER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Sweep object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSWEEP-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 追踪路径、连接模式与拖尾长度

追踪对象既能累积历史位置，也能在当前帧将多个位置连成样条。

- 创建**运动图形 → 追踪对象**，按连接顺序填入**追踪链接**。处理克隆选直接克隆，即可跟踪第一层副本而非生成器轴心。

- **追踪路径**记录运动。采样步幅 1 表示逐帧取样。**限制 → 从结束**设为 24，保留随运动更新的 24 帧尾迹。**从开始**则保留开头。

![追踪路径 (时间) · 连接所有对象 (单一分段) · 连接元素 (独立分段)](./assets/controls.svg)

- **连接所有对象**把条目串成一段。**连接元素**按追踪元素建立不同分段。出现意外交叉时调整链接次序。

- 要生成可渲染管线，在扫描下先放截面，再放追踪对象。折线选线性插值，弧形尾迹选平滑样条。从起始帧重播以重建轨迹。
