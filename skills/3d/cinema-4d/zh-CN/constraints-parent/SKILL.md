---
name: cinema-4d-constraints-parent
title: "约束通道与父对象切换"
description: "按通道跟随变换，或在多个目标间交接控制权并保留对象层级。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["约束", "PSR", "变换", "目标", "父对象"]
sources:
  - title: "Cinema 4D 2026 · Constraint · Transform"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCACONSTRAINT-ID_CA_CONSTRAINT_TAG_PSR_GROUP.html"
  - title: "Cinema 4D 2026 · Constraint · Aim"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCACONSTRAINT-ID_CA_CONSTRAINT_TAG_AIM_GROUP.html"
  - title: "Cinema 4D 2026 · Constraint · Clamp"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCACONSTRAINT-ID_CA_CONSTRAINT_TAG_CLAMP_GROUP.html"
  - title: "Cinema 4D 2026 · Constraint · Parent"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCACONSTRAINT-ID_CA_CONSTRAINT_TAG_PARENT_GROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 约束通道与父对象切换

按通道跟随变换，或在多个目标间交接控制权并保留对象层级。

- 给被驱动对象添加**角色标签 → 约束**。启用**变换**（PSR）并链接目标。关闭 S 保留独立缩放，也可单独限制各轴。

- **目标**让指定轴指向目标对象，上行矢量控制侧倾。**限制**按指定距离约束与点、表面或其他参考的位置关系。

![变换 (P · S · R) · 目标 (轴与上行矢量) · 父对象 (A 100% → B 100%)](./assets/controls.svg)

- 在**父对象 → 目标**添加 A、B。开启维持原始保留初始偏移。交接帧先为接收目标更新局部偏移，再转移权重。

- 先把 A、B 权重记为 100% 和 0%，再记为 0% 和 100%。相邻帧切换，拉开帧距则混合。总强度保持 100% 可完全跟随。
