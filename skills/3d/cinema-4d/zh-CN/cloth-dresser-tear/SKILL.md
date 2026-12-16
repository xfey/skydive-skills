---
name: cinema-4d-cloth-dresser-tear
title: "布料修整、缝合面收缩与撕裂"
description: "将连接的裁片收缩至起始姿态，再用贴图限制撕裂区域。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["布料", "缝合面", "收缩", "布料撕裂"]
sources:
  - title: "Cinema 4D 2026 · Cloth tag · Dresser"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_GROUP_DRESSING.html"
  - title: "Cinema 4D 2026 · Cloth tag · Surface"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_SETTINGS_GROUP.html"
  - title: "Cinema 4D 2026 · Modeling Clothes"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5954.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 布料修整、缝合面收缩与撕裂

将连接的裁片收缩至起始姿态，再用贴图限制撕裂区域。

- 用一排多边形桥接对应裁片边界。裁片加布料标签，贴合表面加碰撞体。在**修整 → 放置状态 → 设置**存储展开布局。

- 面模式选桥接面带，执行**缝合面 → 设置**。宽度指定最终间隔。需要固定的顶点可用固定点保留位置。

![缝合面 (设置) → 收缩 (宽度) → 布料撕裂 (撕裂晚于)](./assets/controls.svg)

- 点击**收缩**（Dress-O-matic）。增加步数让闭合更平缓。将贴合结果设为初始状态，放置状态仍保留原始裁片。

- 在**表面 → 撕裂**启用布料撕裂。**撕裂晚于**指定断裂前允许的拉伸。用贴图降低接缝处阈值，单独设置缝合面只控制修整。
