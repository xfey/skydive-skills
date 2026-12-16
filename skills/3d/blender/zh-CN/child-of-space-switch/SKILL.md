---
name: blender-child-of-space-switch
title: "子级约束的反向矩阵与动画空间切换"
description: "用影响关键帧切换父级，补偿主体变换以保持交接帧连续。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["子级", "设置反向", "影响", "空间切换"]
sources:
  - title: "Blender 4.5 · 子级约束"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/constraints/relationship/child_of.html"
  - title: "Blender 4.5 · 堆栈"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/constraints/interface/stack.html"
  - title: "Blender 4.5 · 编辑关键帧"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/keyframes/editing.html"
---

# 子级约束的反向矩阵与动画空间切换

每个子级约束单独保存反向矩阵。设置反向可抵消新目标的当前变换，原父级停用时丢失的运动仍需补偿。

- 选无父级物体，在 **物体约束 → 添加物体约束 → 子级** 为两个目标分别建约束 A、B。保留全部变换通道以使用完整矩阵。

- 其他约束 **影响** 设 **0**，A 设 **1**，指定目标并在建立关系时点 **设置反向**。**清除反向** 移除此补偿。

- 第 `f−1` 帧悬停各变换和影响字段按 **I** 插帧，A 为 1、B 为 0。第 `f` 帧切换前用独立参照记录当前世界姿态。

![交接帧的影响](./assets/controls.svg)

- 可在无父级空物体上用 **复制变换** 指向主体，从约束菜单应用该约束。将 A 归零，使主体匹配已固定的空物体，给补偿后的变换插帧。

- 第 `f` 帧将 B 设为 1，点 B 的 **设置反向**，给两项影响插帧。曲线编辑器按 **T → 常量** 硬切。反向矩阵固定不变，再次连接且偏移不同时另建约束。
