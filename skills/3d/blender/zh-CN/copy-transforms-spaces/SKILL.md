---
name: blender-copy-transforms-spaces
title: "复制变换的空间、混合顺序与切变"
description: "指定目标读取空间与主体应用空间，控制矩阵前乘、后乘或替换。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["复制变换", "世界空间", "局部空间", "约束"]
sources:
  - title: "Blender 4.5 · 复制变换约束"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/constraints/transform/copy_transforms.html"
  - title: "Blender 4.5 · 通用选项"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/constraints/interface/common.html"
  - title: "Blender 4.5 · 堆栈"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/constraints/interface/stack.html"
---

# 复制变换的空间、混合顺序与切变

约束按目标空间读取变换，再将结果解释为主体空间中的变换。

- 打开 **物体约束 → 添加物体约束 → 复制变换**。姿态骨骼在姿态模式使用 **骨骼约束**。指定目标物体，目标为骨架时可继续选骨骼。

- 两端均选 **世界空间**，**混合 → 替换**，**影响 1**，父级不同时仍可匹配世界变换。

- 两端均用 **局部空间** 可在对应父级坐标系间传递局部运动。父级朝向或骨骼静置朝向不同时，最终世界方向也会不同。

![目标 T 与主体 O 的顺序](./assets/controls.svg)

- **初始前(完整)** 把目标当作父级，**初始后(完整)** 把目标当作子级。完整矩阵相乘时旋转与非均匀缩放可能引入切变。

- **删除目标切变** 在混合前清理转换后的目标矩阵。分通道组合可选拆分通道。下方的替换约束可能覆盖上方结果。
