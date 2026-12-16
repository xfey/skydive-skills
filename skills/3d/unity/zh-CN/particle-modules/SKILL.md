---
name: unity-particle-modules
title: "粒子发射、生命周期曲线与子发射器"
description: "估算存活粒子数，按归一化年龄控制大小并串联事件爆发。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "Particle System", "Emission", "Curves", "Sub Emitters"]
sources:
  - title: "Unity 6 · 发射 (Emission) 模块参考"
    url: "https://docs.unity3d.com/cn/current/Manual/PartSysEmissionModule.html"
  - title: "Unity 6 · 子发射器 (Sub Emitters) 模块参考"
    url: "https://docs.unity3d.com/cn/current/Manual/PartSysSubEmitModule.html"
---

# 粒子发射、生命周期曲线与子发射器

**GameObject → Effects → Particle System**

估算存活粒子数，按归一化年龄控制大小并串联事件爆发。

- 主模块设置 **Start Lifetime**、**Start Speed** 与 **Simulation Space**。Local 跟随发射器，World 让已发射粒子留在世界空间。

- **Emission → Rate over Time** 为每秒发射数。每秒 30 个、寿命固定 2 秒，约同时存活 60 个，受 **Max Particles** 限制。

- **Rate over Distance** 随移动距离发射。用 **Bursts** 在指定时间定量爆发，调整循环次数、间隔和概率。

![Emission 每秒 30 个 · Size 年龄 0 → 1 · Death 子系统爆发](./assets/controls.svg)

- 启用 **Size over Lifetime**，在数值菜单选 Curve。横轴 0–1 从出生到死亡，纵值乘以初始大小。

- **Random Between Two Curves** 让粒子在两曲线间变化。用 **Color over Lifetime** 渐变透明度键单独控制淡出。

- 在 **Sub Emitters → +** 指定子系统并选出生、碰撞或死亡事件。死亡触发时给子系统设爆发，再选继承颜色或大小。
