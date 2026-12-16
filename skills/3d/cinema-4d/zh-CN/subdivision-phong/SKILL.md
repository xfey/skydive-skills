---
name: cinema-4d-subdivision-phong
title: "细分曲面权重与平滑着色断边"
description: "细分曲面改变轮廓，平滑着色控制光照如何跨越已有的边。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Catmull-Clark", "细分曲面权重", "平滑着色角度"]
sources:
  - title: "Cinema 4D 2026 · Subdivision Surface · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSDS-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Weight Subdivision Surface"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLSETSDSWEIGHT.html"
  - title: "Cinema 4D 2026 · Phong Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TPHONG-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Break Phong Shading"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5680.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 细分曲面权重与平滑着色断边

细分曲面改变轮廓，平滑着色控制光照如何跨越已有的边。

- 选控制网格，**⌥+单击**（Windows **Alt+单击**）细分曲面。在对象页可将视窗细分设为 1、渲染设为 2。Catmull-Clark 每级把一个规则四边面分成四个。

- 在可编辑子级选边，按 **M~R** 拖动提高折痕权重。数值保存在权重标签内。若要控制过渡宽度，可增设支撑边。

![Catmull-Clark (每级四边面 ×4) · 细分曲面权重 (M~R) · 平滑着色角度 (89° < 90°)](./assets/controls.svg)

- 在**平滑标签**（Phong）启用**角度限制**。设为 89° 时直角保持锐利，较小夹角可平滑，网格轮廓不变。

- 选边执行 **⇧C → 断开平滑着色(Phong)**，开启**使用边断开**及角度限制。设为 180° 可只按指定断边控制。
