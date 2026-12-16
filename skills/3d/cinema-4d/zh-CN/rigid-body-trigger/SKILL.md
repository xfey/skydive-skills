---
name: cinema-4d-rigid-body-trigger
title: "刚体碰撞外形与动画接管时机"
description: "选择碰撞代理，指定关键帧运动何时交给动力学解算。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["刚体", "Bullet", "XPBD", "立即", "在速度峰值", "在碰撞"]
sources:
  - title: "Cinema 4D 2026 · Rigid Body · Collider"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TRIGIDBODY-RIGIDBODY_PBD_COLLISION_GROUP.html"
  - title: "Cinema 4D 2026 · Rigid Body · Dynamics"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TRIGIDBODY-RIGIDBODY_PBD_CUSTOM_START_GROUP.html"
  - title: "Cinema 4D 2026 · Dynamics Body Tag · Dynamics"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DYNRIGIDBODYTAG-RIGID_BODY_GROUP_DYNAMICS.html"
  - title: "Cinema 4D 2026 · Dynamics Body Tag · Collision"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DYNRIGIDBODYTAG-RIGID_BODY_GROUP_COLLISION.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 刚体碰撞外形与动画接管时机

选择碰撞代理，指定关键帧运动何时交给动力学解算。

- 统一 XPBD 用**模拟标签 → 刚体**。旧 Bullet 场景用**动力学体 → 碰撞**。两个系统的碰撞世界独立，交互对象应使用同一解算器。

- 在**碰撞体 → 碰撞外形**用球体或盒子简化形状，用凸壳近似实心轮廓，三角形网格保留凹槽。边距会影响可见间隙。

![立即 (开始帧) · 在速度峰值 (首个峰值) · 在碰撞 (速度阈值)](./assets/controls.svg)

- 在**动力学 → 触发**中，立即从首帧开始，选**在速度峰值**可在首次速度峰值时接管动画，**在碰撞**则等到接触速度达到阈值。

- 开启**自定义初速度**指定方向与速率。启用对象坐标后方向随对象旋转。角速度另设轴向与速率。
