---
name: cinema-4d-symmetry-hub
title: "建模对称中心与对称生成器"
description: "对称中心联动已有组件，对称生成器则由源侧生成副本。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["对称中心", "平面", "放射", "焊接"]
sources:
  - title: "Cinema 4D 2026 · Symmetry"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Symmetry.html"
  - title: "Cinema 4D 2026 · Symmetry Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSYMMETRYGENERATOR-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 建模对称中心与对称生成器

对称中心联动已有组件，对称生成器则由源侧生成副本。

- 按 **⌥W**（Windows **Alt+W**）切换对称建模。在**对称中心**的平面模式指定 X、Y 或 Z，选择对象、世界或工作平面空间。显示平面可定位镜面。

- **拓扑**按连接关系匹配姿态不对称的两侧。**放射**绕轴重复编辑，分为八份时间隔 45°。

![平面 (⌥W · Alt+W) · 放射 (360° ÷ 8) · 焊接 (容差)](./assets/controls.svg)

- 补出另一半时，**⌥+单击**（Windows **Alt+单击**）对称生成器。指定来源方向，如 +X 到 −X，沿平面切割跨界的面。

- 开启焊接，容差应小于无关点之间的距离。通过复制到对称中心和从对称中心粘贴，在生成器与建模工具间同步平面。
