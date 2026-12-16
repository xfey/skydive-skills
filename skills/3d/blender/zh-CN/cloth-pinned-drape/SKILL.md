---
name: blender-cloth-pinned-drape
title: "钉固布料、碰撞垂坠与褶皱烘焙"
description: "用渐变钉固权重与合适的碰撞距离控制网格，烘焙稳定垂坠形态。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# 钉固布料、碰撞垂坠与褶皱烘焙

以 1 米见方的挂布为例，网格间距约 2 厘米，在摆动路径中放一根圆杆。

1. 两物体应用缩放。编辑模式在`物体数据 → 顶点组 → 指定`将顶行加入 **Pins**，权重 **1**，下一行权重 **0.4**。
2. 圆杆启用 **物理 → 碰撞**。起始帧布片与碰撞外壳留开间隙。网格开启 **布料**，在 **形状 → 钉固顶点组** 选 Pins。
3. 从 **质量步数 8**、**物体碰撞 → 距离 0.005 m** 开始。布褶会互相接触时开启 **自碰撞**，距离先试 **0.004 m**。

![钉固权重 · 顶行 · 1.0 · 过渡行 · 0.4](./assets/setup-cloth.svg)

4. 从第 **1** 帧播放。静止起步就炸开时检查初始穿插与自碰撞距离。快速撞穿则先提高质量步数。
5. 在布料之后依次加 **表面细分** 和 **实体化**，让模拟只处理单层网格，显示时再平滑加厚。
6. 在`布料 → 缓存`设 **1–120**，回第 1 帧，在物体模式点 **烘焙**。修改钉固或碰撞前先 **删除烘焙**，再重新烘焙。

![布料求值顺序 · 布料 / 单层 · 表面细分 · 实体化 / 厚度](./assets/result-stack.svg)
