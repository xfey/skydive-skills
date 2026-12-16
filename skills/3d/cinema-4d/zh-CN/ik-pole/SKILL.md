---
name: cinema-4d-ik-pole
title: "IK 链末端、目标与极向量"
description: "分别指定链的范围、追踪目标与稳定弯曲平面的方向。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["IK", "结束", "目标", "极向量"]
sources:
  - title: "Cinema 4D 2026 · IK · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCAIK-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Joint · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLCAJOINT-MDATA_MAINGROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# IK 链末端、目标与极向量

分别指定链的范围、追踪目标与稳定弯曲平面的方向。

- 在首关节添加**角色标签 → IK**，把末端关节拖到**结束**。两段骨骼预留轻微弯曲可确定首选方向。

- 点击添加目标。将生成的控制器置于被驱动层级之外，动画其位置。需要用骨骼总长限制可达距离时关闭伸展。

![结束 (末端关节) · 目标 (目标位置) · 极向量 (弯曲平面)](./assets/controls.svg)

- 平面弯曲选**二维**解算。添加极向量对象并移向预期弯曲侧。极点、根与目标共线会使弯曲平面不确定。

- 用极向量轴或扭转调整侧倾。给 **IK/FK** 设置关键帧前，先让 FK 关节旋转匹配当前姿态，减少切换跳变。
