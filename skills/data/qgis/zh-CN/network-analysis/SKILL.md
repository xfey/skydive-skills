---
name: qgis-network-analysis
title: "线网最短路径与服务区"
description: "按长度或时间寻路，用有向边与出行成本限定可达范围。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["最短路径", "最快", "服务区", "拓扑容差", "方向字段"]
sources:
  - title: "QGIS 3.44 · 网络分析"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/networkanalysis.html"
---

# 线网最短路径与服务区

网络工具沿连通线段行进。没有共用节点的交叉口可能无法通行。

1. 在 **数据处理 → 工具箱** 打开 **最短路径（点到点）**，选线网并在画布拾取起终点。端点会定位到网络上。

2. 设置 **与网络的最远点距离** 可排除远离网络的端点。留空会吸附到最近边，即使相距很远。

![网络成本与可达范围](./assets/controls.svg)

3. **最短** 最小化距离，**最快** 按千米/时的速度字段或默认速度最小化时间。更长的边也可能成本更低。

4. 在高级参数将 **方向字段** 映射到正向、反向和双向值。正向沿数字化方向。**拓扑容差** 可连接近邻节点，过大也会连通邻近平行路线。

5. 用 **服务区（从点）** 返回可达路段。最短模式按图层单位输入距离，最快模式以小时输入时间，成本 0.25 即 15 分钟。
