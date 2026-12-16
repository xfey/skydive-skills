---
name: blender-ik-pole-target
title: "反向运动学的链长、极向目标与弯曲平面"
description: "在链末骨骼添加 IK 约束，用独立极向目标稳定弯曲方向。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["反向运动学", "IK", "极向目标", "链长"]
sources:
  - title: "Blender 4.5 · 反向运动学约束"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/constraints/tracking/ik_solver.html"
  - title: "Blender 4.5 · 反向运动学"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/armatures/bones/properties/inverse_kinematics.html"
---

# 反向运动学的链长、极向目标与弯曲平面

目标控制链端位置，极向目标绕根部至目标的连线确定弯曲平面。

- 骨架编辑模式下让两节骨骼略微弯曲。目标与极向控制骨放在求解链之外。姿态模式选第二节骨骼。

- 用 **骨骼约束 → 添加骨骼约束 → 反向运动学** 或 **Shift+I**，**目标** 指定控制物体或骨架及控制骨。

- 开启 **使用尾部**，**链长 2** 求解当前骨骼与上一级父骨。**0** 包含全部祖先骨骼。关闭 **拉伸** 可保持长度。

![极向目标与链轴的距离](./assets/controls.svg)

- 将 **极向目标** 放在中间关节沿预期弯曲方向的外侧。**极向角度** 先按 90° 调整，再按骨骼扭转微调。极向目标与链轴共线时平面不稳定。

- IK 在链上普通约束之后求值，列表位置不改变该顺序。需要后处理时用 **复制变换** 把解算结果传给另一条骨骼链。
