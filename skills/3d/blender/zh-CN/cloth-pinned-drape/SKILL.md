---
name: blender-cloth-pinned-drape
title: "布料钉固权重、碰撞距离与缓存顺序"
description: "按顶点控制固定程度，将碰撞精度与渲染厚度分开调整。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["布料", "钉固顶点组", "碰撞", "缓存", "烘焙"]
sources:
  - title: "Blender 4.5 · 形状"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/cloth/settings/shape.html"
  - title: "Blender 4.5 · 碰撞"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/cloth/settings/collisions.html"
  - title: "Blender 4.5 · 烘焙物理模拟"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/baking.html"
---

# 布料钉固权重、碰撞距离与缓存顺序

钉固权重使顶点趋向输入位置。排在布料上方的修改器可驱动这些位置。

- 物体模式按 **Ctrl+A → 缩放**。编辑模式在`物体数据 → 顶点组 → 指定`中给锚点设权重 **1**，过渡点设 **0.4**，自由顶点不入组。

- 碰撞体启用 **物理 → 碰撞**。形变网格开启 **布料**，在 **形状 → 钉固顶点组** 指定该组，起始帧留出碰撞间隙。

- 顶点间距 **20 mm** 时可试 **质量步数 8**、**碰撞 → 物体碰撞 → 距离 5 mm**。布褶互相接触时开启 **自碰撞**，距离先试 **4 mm**。

![钉固权重 · 顶行 · 1.0 · 过渡行 · 0.4](./assets/setup-cloth.svg)

- 从第 **1** 帧播放。静止起步就炸开时检查初始穿插与自碰撞距离。快速撞穿则先提高质量步数。

- 在布料之后依次加 **表面细分** 和 **实体化**，让模拟只处理单层网格，显示时再平滑加厚。

- 在 **布料 → 缓存** 设帧范围，回物体模式点 **烘焙**。修改权重或碰撞参数前先 **删除烘焙**。

![布料求值顺序 · 布料 / 单层 · 表面细分 · 实体化 / 厚度](./assets/result-stack.svg)
