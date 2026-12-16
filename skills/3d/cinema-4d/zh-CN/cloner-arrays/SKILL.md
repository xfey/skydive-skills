---
name: cinema-4d-cloner-arrays
title: "克隆间距、网格与放射排列"
description: "固定步长可延长阵列，固定总长可在同一范围重新分布克隆。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["克隆", "线性", "网格", "放射"]
sources:
  - title: "Cinema 4D 2026 · Cloner Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_CLONER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Cloner Object · Transform"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_CLONER-ID_MG_TRANSFORM_GROUPTRANSFORM.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 克隆间距、网格与放射排列

固定步长可延长阵列，固定总长可在同一范围重新分布克隆。

- 选源对象，**⌥+单击**（Windows **Alt+单击**）**运动图形 → 克隆**。在对象页切换排列。2026.1 起可用基础分布访问这些模式。

- **线性**模式下，每步数值表示相邻增量。N 个克隆的跨度为 (N − 1) × 步长。**终点**则插值到固定的末端变换。

![线性 (8 个间隔 × 20 = 160) · 网格 (9 × 3 × 1 = 27) · 放射 (360° ÷ 9 = 40°)](./assets/controls.svg)

- **网格**总数为 X、Y、Z 数量之积，某轴取 1 即为平面。按每步设置尺寸可固定中心间距。**蜂窝**让行或列交错。

- 完整的**放射**环由平面和半径确定，等分时夹角为 360° ÷ N。用**变换**统一调整副本自身朝向，无需修改环半径。
