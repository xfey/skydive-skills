---
name: unity-navmesh-areas
title: "导航区域成本、链接与障碍物雕刻"
description: "区分路径偏好与禁行区域，以及局部避障与路径重算。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "NavMesh", "Area Mask", "NavMesh Link", "Carve"]
sources:
  - title: "AI Navigation 2.0 · Navigation Areas and Costs"
    url: "https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html"
  - title: "AI Navigation 2.0 · NavMesh Obstacle component"
    url: "https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshObstacle.html"
  - title: "AI Navigation 2.0 · NavMesh Link component"
    url: "https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshLink.html"
---

# 导航区域成本、链接与障碍物雕刻

**Window → AI → Navigation → Areas**

区分路径偏好与禁行区域，以及局部避障与路径重算。

- 命名区域并设成本。路径段代价约为距离乘区域成本。成本 3 时，长度 4 的代价约为 12。

- 添加 **NavMesh Modifier** 开启 **Override Area**，或用 **NavMesh Modifier Volume** 标记区域。重新烘焙导航表面。

- 在 **NavMesh Agent → Area Mask** 排除区域可禁止通行。高成本只降低选路偏好。

![Cost 选路偏好 · Link 连接孤岛 · Carve 挖出障碍区](./assets/controls.svg)

- 添加 **NavMesh Link** 跨越断开区域。将起止点放在兼容表面，设置代理类型、宽度、区域及双向通行。

- 未开启 Carve 的 **NavMesh Obstacle** 参与局部避障。开启 **Carve** 会在网格挖孔，让路径绕过阻断区。

- 启用 **Carve Only Stationary** 后，移动超过 Move Threshold 会移除孔洞。静止达到 Time To Stationary 后重新挖孔。
