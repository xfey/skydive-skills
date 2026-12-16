---
name: cinema-4d-soft-body-poles
title: "柔体极点、柔软度与静止长度"
description: "柔体以内部距离约束支撑形体，表面仍能弯曲拉伸。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["柔体", "表面", "极点", "目标长度"]
sources:
  - title: "Cinema 4D 2026 · Cloth tag · Soft Body"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_STRUT_SOFTBODY_GROUP.html"
  - title: "Cinema 4D 2026 · Cloth tag · Surface"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_SETTINGS_GROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 柔体极点、柔软度与静止长度

柔体以内部距离约束支撑形体，表面仍能弯曲拉伸。

- 用**模拟标签 → 柔体**，或在布料标签开启柔体。打开**绘制**观察跨越网格、连接不同点的内部极点约束。

- 在**创建**中限制长度，设定每点最大极点数。改变网格后刷新。最大长度太短会让厚实区域缺少支撑。

![表面 (弯曲度) · 极点 (每点最大数量) · 目标长度 (100% = 静止长度)](./assets/controls.svg)

- 提高**柔软度**可让内部支撑受力变形。若要保持整体形状并允许表面折叠，单独提高**表面 → 弯曲度**。可用贴图局部控制。

- 柔体**目标长度**缩放内部极点的静止长度，表面的目标长度只影响表面边。低于 100% 会收缩相应结构。极点撕裂可在受力时释放内部支撑。
