---
name: cinema-4d-mograph-selection-cache
title: "MoGraph 选集、权重绘制与缓存回放"
description: "按克隆限制效果器，再烘焙计算后的变换以便稳定回放。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["MoGraph 选集", "MoGraph 权重图", "MoGraph 缓存"]
sources:
  - title: "Cinema 4D 2026 · MoGraph Selection · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMGSELECTION-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · MoGraph Weightmap"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMGWEIGHT.html"
  - title: "Cinema 4D 2026 · MoGraph Cache · Build"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMOGRAPH_CACHE-MGCACHETAG_GROUP_BUILD.html"
  - title: "Cinema 4D 2026 · MoGraph Cache · Playback"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMOGRAPH_CACHE-MGCACHETAG_GROUP_PLAYBACK.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# MoGraph 选集、权重绘制与缓存回放

按克隆限制效果器，再烘焙计算后的变换以便稳定回放。

- 选克隆并用 **⇧C → MoGraph 选集**标记副本。将标签拖到**效果器 → 选集**，只让标记的索引响应。

- 用MoGraph 权重绘制画笔绘制渐变影响，将权重图标签拖入同一栏。强度满值时，25% 权重让 80 cm 偏移变成 20 cm。

![MoGraph 选集 (0 或 1) → MoGraph 权重图 (0% … 100%) → MoGraph 缓存 (范围 → 烘焙)](./assets/controls.svg)

- 给生成器加 **MoGraph 缓存**标签。在构建页选择范围后烘焙动画，或只烘焙当前帧。烘焙到文件可外置缓存。

- 在回放页调偏移和循环。修改效果器前先关闭回放。数量或顺序变化可能改变索引对应关系，重新烘焙前更新蒙版。
