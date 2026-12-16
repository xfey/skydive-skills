---
name: cinema-4d-cloner-object
title: "对象分布、法线朝向与克隆密度"
description: "可跟随目标拓扑精确布点，也可独立采样表面或内部。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["克隆", "顶点", "边", "表面"]
sources:
  - title: "Cinema 4D 2026 · Cloner Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_CLONER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Matrix Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_MATRIX-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 对象分布、法线朝向与克隆密度

可跟随目标拓扑精确布点，也可独立采样表面或内部。

- 在**运动图形 → 克隆 → 对象**中选对象模式。要复制的网格做子级，另将分布目标拖入**对象**链接。

- **顶点**按点复制，**边**沿边布置，**多边形中心**每面生成一个。重建拓扑会改变克隆数与编号。

![顶点 (点数) · 边 (边中心) · 表面 (数量与种子)](./assets/controls.svg)

- **表面**使用数量和种子。比较密度时固定种子。**体积**填充内部，宜用闭合目标。兼容的选集标签可限制分布区域。

- 开启排列克隆，让局部 Z 轴跟随法线。副本侧向时在**变换 → 旋转**校正。要复用布点，可将矩阵对象链接为目标。
