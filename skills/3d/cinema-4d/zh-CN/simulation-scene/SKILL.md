---
name: cinema-4d-simulation-scene
title: "模拟场景的缩放、子步骤与缓存"
description: "区分解算器的尺寸基准、时间采样和约束收敛，再缓存相互作用的对象。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["模拟场景", "XPBD", "帧", "子步骤", "缓存场景"]
sources:
  - title: "Cinema 4D 2026 · The Simulation System"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Simulation.html"
  - title: "Cinema 4D 2026 · Simulation Scene · Scene"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPBDSCENE-PBDSCENE_GROUP_SCENEPROPERTIES.html"
  - title: "Cinema 4D 2026 · Simulation Scene · Simulation"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPBDSCENE-PBDSCENE_GROUP_XPBDPROPERTIES.html"
  - title: "Cinema 4D 2026 · Cloth tag · Cache"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-SIMULATION_CACHE_GROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 模拟场景的缩放、子步骤与缓存

区分解算器的尺寸基准、时间采样和约束收敛，再缓存相互作用的对象。

- 按 **⌘D**（Windows **Ctrl+D**）打开**项目设置 → 模拟 → 场景**。单独的模拟场景对象有自己的元素和力场列表，需交互的对象应在同一场景。

- 重力沿 −Y 作用，额外的重力场会叠加。尺寸极端导致不稳定时，让**场景缩放**接近典型物体尺寸，如米级网格取 100 cm。

![帧 (1 ÷ 30 秒) → 子步骤 (4 × 1⁄120 秒) → 缓存场景 (全部交互)](./assets/controls.svg)

- 在**模拟**页提高**子步骤**捕捉高速接触。正常速度下 30 fps、四个子步骤对应每步 1⁄120 秒。持续拉伸或关节漂移时提高**迭代**。

- 回起始帧，在模拟标签选**缓存 → 缓存场景**。缓存对象仅存单体结果。改变时间、拓扑或力场后清除场景缓存。
