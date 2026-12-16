---
name: cinema-4d-alembic-export
title: "Alembic 烘焙、坐标空间与缓存交换"
description: "指定帧范围、单位比例与变换空间，将计算后的动画烘焙到 .abc。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["来源", "帧范围", "Alembic"]
sources:
  - title: "Cinema 4D 2026 · Bake as Alembic / and Delete"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/58201.html"
  - title: "Cinema 4D 2026 · Alembic Export Settings · Alembic Export Settings"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FALEMBICEXPORT-ABCEXPORT_GROUP.html"
  - title: "Cinema 4D 2026 · Alembic"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/50804.html"
  - title: "Cinema 4D 2026 · Cloth tag · Cache"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-SIMULATION_CACHE_GROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# Alembic 烘焙、坐标空间与缓存交换

指定帧范围、单位比例与变换空间，将计算后的动画烘焙到 .abc。

- 选动画分支用 **⇧C → 烘焙为 Alembic**，交换场景用**文件 → 导出 → Alembic**。缓存保存计算后的采样，后续调参需保留原绑定。

- 设置帧区间，部分导出选仅限所选。模拟场景先缓存相互作用的对象，即使从中途开始导出也能读取正确状态。

![来源 (计算后的几何) → 帧范围 (开始 → 结束) → Alembic (.abc)](./assets/controls.svg)

- 省略父级时为所选对象启用**全局坐标**。导出完整层级时保留局部坐标。匹配缩放与目标单位，避免二次换算。

- 按下游支持选择带权重的细分控制网格或计算后的表面。摄像机和样条按需启用。导入时用相同帧率对照首尾帧。
