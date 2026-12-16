---
name: cinema-4d-surface-topology
title: "连接、加厚与重构网格"
description: "分别用生成器焊接重合接缝、添加壳厚、重建布线，保留各阶段参数。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["连接", "加厚", "重构网格"]
sources:
  - title: "Cinema 4D 2026 · Connect Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OCONNECTOR-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Thicken · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSOLIDIFYGENERATOR-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Remesh · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OREMESH-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 连接、加厚与重构网格

分别用生成器焊接重合接缝、添加壳厚、重建布线，保留各阶段参数。

- 把网格放入**连接**下。开启焊接，将容差提高到刚好闭合缝隙。相交面仍留在内部，需要单独处理。

- 选中连接，**⌥+单击**（Windows **Alt+单击**）加厚。厚度控制两面间距，位置控制内外分配。壳体向内生长时检查法线。

![连接 (焊接与容差) → 加厚 (厚度) → 重构网格 (多边形数量)](./assets/controls.svg)

- 在急弯处使用高级模式的限制选项。只要侧壁和一层表面时可关闭一侧封顶。细分数增加侧壁分段。

- 最外层用**重构网格**，按多边形数量设定目标。保留折痕或用可编辑样条引导布线。重构会改变点序，权重绑定应放在此后。
