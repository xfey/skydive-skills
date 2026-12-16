---
name: blender-fluid-modular-cache
title: "流体重播、模块化缓存与二次烘焙"
description: "区分数据、液体网格与气体噪波阶段，按依赖关系释放需要重算的缓存。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["流体", "模块化", "可恢复", "烘焙网格", "烘焙噪波"]
sources:
  - title: "Blender 4.5 · 缓存"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/fluid/type/domain/cache.html"
  - title: "Blender 4.5 · 网格"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/fluid/type/domain/liquid/mesh.html"
  - title: "Blender 4.5 · 噪波"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/fluid/type/domain/gas/noise.html"
---

# 流体重播、模块化缓存与二次烘焙

液体网格和气体噪波读取基础模拟，可独立调整派生结果的精细程度。

- 选域打开 **物理属性 → 流体 → 缓存**。各域用不同目录并指定帧范围。**重播** 需从起始帧用 **播放每帧** 顺序播放。

- 选择 **模块化**，首次烘焙前启用 **可恢复**，为后续阶段保存必要数据。在 **设置** 点 **烘焙数据**。

- 液体开启 **网格** 并点 **烘焙网格**。提高 **Upres系数** 可细化表面重建，增大 **粒子半径** 能填缝，也可能合并相邻薄层。

![模块化缓存依赖](./assets/controls.svg)

- 气体在基础数据完成后开启 **噪波**，点 **烘焙噪波**。提高噪波分辨率可在已有运动上增添细节，无法补回缺失的大尺度流动。

- 只改二次参数时用 **释放网格** 或 **释放噪波**。改解算器先释放这些结果再 **释放数据**。**全部 → 烘焙全部** 一次运行已开启阶段，**全部释放** 后完整重算。
