---
name: blender-uv-pin-relax
title: "UV 钉固、实时展开与最小化拉伸"
description: "重新展开时固定 UV 坐标，保持边界并重新分配内部拉伸。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["UV 编辑器", "钉固", "实时展开", "最小化拉伸"]
sources:
  - title: "Blender 4.5 · 编辑 UV"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/meshes/uv/editing.html"
  - title: "Blender 4.5 · UV 操作"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/meshes/editing/uv.html"
---

# UV 钉固、实时展开与最小化拉伸

钉固约束展开求解，仍可直接用变换工具移动钉固点。

- 编辑模式选面，在 UV 编辑器关掉 **UV 选区同步**，可独立选择接缝两侧的 UV 面拐。

- 选相隔一定距离的两个 UV 点，按 **P** 或用 **UV → 钉固**。两点确定基准跨度，只钉一点仍可能绕点旋转。

- 开启 **UV → 实时展开**，按 **G** 移动钉固点，变换过程中自由 UV 随之重算。锚点过多可能使拉伸集中。

![固定锚点与自由内部 UV](./assets/controls.svg)

- 选中孤岛，按 **F3 → 最小化拉伸**。逐步增加迭代次数，校正过度时用 **混合** 向原始 UV 回调。

- 按 **Option+P**（Windows **Alt+P**）取消选中 UV 的钉固。需要拼排时保持位置，还要在 **拼排孤岛** 单独设置钉固锁定方式。
