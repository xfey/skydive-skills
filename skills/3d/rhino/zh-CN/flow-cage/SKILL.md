---
name: rhino-flow-cage
title: "沿着曲面流动与变形控制器衰减"
description: "按曲面坐标映射几何，或通过控制器分配变形。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["FlowAlongSrf", "Dir", "CageEdit", "UDT", "UV", "变形"]
sources:
  - title: "McNeel · Rhino 8 · FlowAlongSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/flowalongsrf.htm"
  - title: "McNeel · Rhino 8 · CageEdit"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/cageedit.htm"
  - title: "McNeel · Rhino 8 · Dir"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/dir.htm"
---

# 沿着曲面流动与变形控制器衰减

Rhino 的通用变形技术（UDT）包括沿曲面流动与控制器变形。两者使用不同的变形参考。

- 在**变动 → 沿着曲面流动** `_FlowAlongSrf` 中依次选物件、基准面、目标面。开启**自动调整**时，靠近对应角点及同向边点选以指定原点和 U 向。

- 关闭时用**方向** `_Dir` 查看实际 UV 与法线。目标面的参数分布不均会拉伸映射。**硬性**让各物件整体移动。

![沿着曲面流动与变形控制器衰减 · 基准面 · UV / 目标面 · UV / 变形控制器编辑](./assets/controls.svg)

- 用**变形控制器编辑** `_CageEdit` 选受控物件，再选**边框方块**。逐轴设置点数与阶数，增加点数可更局部地调形。移动控制器点可共同改变受控物件。

- **全局**影响整个选集，**局部**按控制器周围的**衰减距离**作用。**维持结构**限制曲线和曲面增加控制点，可能降低拟合精度。
