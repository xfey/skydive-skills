---
name: cinema-4d-selection-fields
title: "选集标签与域的阈值"
description: "用域把连续数值转为二值选集，或用顶点贴图保留连续权重。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["线性域", "顶点贴图", "选集"]
sources:
  - title: "Cinema 4D 2026 · Polygon Selection Tag"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TPOLYGONSELECTION.html"
  - title: "Cinema 4D 2026 · Polygon Selection Tag · Fields"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TPOLYGONSELECTION-POLYGONSELECTIONTAG_FIELDGROUP.html"
  - title: "Cinema 4D 2026 · Vertex Map Tag · Fields"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TVERTEXMAP-ID_TAGFIELDGROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 选集标签与域的阈值

用域把连续数值转为二值选集，或用顶点贴图保留连续权重。

- 选面后执行 **⇧C → 存储选集**。为标签命名并拖到材质标签的**选集**栏。另存新集合前先取消选中原选集标签。

- 在多边形选集标签启用**使用域**并添加线性域。移动或旋转域即可移动边界，无需重新选面。

![线性域 (0 → 1) → 顶点贴图 (0% … 100%) → 选集 (容差 50%)](./assets/controls.svg)

- 在**域**中把**容差**设为 50%，大于 0.5 的值入选。提高容差可接纳更小的值。要让变形器逐渐生效，可改用顶点贴图。

- **使用变形后的点**会在变形后采样。若贴图用于限制同一变形器，应关闭该项，让变形器先取得权重。
