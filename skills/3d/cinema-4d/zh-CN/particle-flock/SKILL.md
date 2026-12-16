---
name: cinema-4d-particle-flock
title: "粒子力场、群集与捕食者和猎物"
description: "将外部加速度、邻域转向和两个群组间的交互结合起来。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024.4–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["粒子", "吸引场", "群集", "捕食者与猎物"]
sources:
  - title: "Cinema 4D 2026 · Flock · Flock"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPFLOCK-FP_FLOCK_OBJECT_GROUP.html"
  - title: "Cinema 4D 2026 · Predator Prey · Object"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPPREDATORPREY-FP_PREDATOR_PREY_OBJECT_GROUP.html"
  - title: "Cinema 4D 2026 · Forces"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5456.html"
  - title: "Cinema 4D 2026 · Field Force Object"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFIELDFORCE.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 粒子力场、群集与捕食者和猎物

将外部加速度、邻域转向和两个群组间的交互结合起来。

- 在**模拟 → 力场**中，重力场提供定向加速度，吸引场拉向原点，湍流使流向随位置变化。需要从域采样方向时用**域力场**。

- 把**群集**放在粒子群组下。凝聚让粒子靠近邻居，分离避免拥挤，速度对齐统一运动方向。分离半径宜小于凝聚半径。

![吸引场 (中心) · 群集 (分离) · 捕食者与猎物 (追逐半径)](./assets/controls.svg)

- 先设置最高速度，再提高强度。缩窄视域可排除后方邻居。最大检查数限制邻域搜索开销。

- 添加**捕食者与猎物**并分别链接两个群组。独立设置追逐和逃离半径。接触半径与接触行为决定何时转换或移除粒子。
