---
name: illustrator-gradient-mesh
title: "渐变网格：网格点布局与高光手柄控制"
description: "渐变网格通过可编辑的网格点和面片分布颜色，用方向手柄控制明暗过渡的形状。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [渐变网格, 网格点, 明暗, 高光]
sources:
  - title: "创建网格对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-meshes/create-mesh-objects.html"
  - title: "编辑网格对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-meshes/edit-mesh-objects.html"
---

# 渐变网格：网格点布局与高光手柄控制

每个交点都能设色，交点之间的曲线决定颜色在表面上的扩散方向。

1. **设置密度**　选中填色路径，执行 `对象 > 创建渐变网格`。从 **4 行 × 4 列**等稀疏网格开始。增加网格线便于局部控制，也会影响相邻面片。
2. **选择外观**　**平铺**保留原色。**居中**和**边缘**根据**高光**百分比分别向中心或周边加入白色。

![渐变网格的 4 × 4 个面片 · 网格线顺着轮廓弯曲 · 为单个交点着色](./assets/setup.svg)

3. **分配颜色**　用**网格工具**（**U**）选交点。从 `窗口 > 色板` 将色板拖到点上可局部改色，拖入面片可扩大着色区域。
4. **塑造高光**　用**直接选择工具**（**A**）将相邻暗色点移近亮点，收窄过渡区。沿目标轮廓拖动方向手柄，避免相邻网格线相交。
5. **调整密度**　用 **U** 单击加点。按住 **Shift** 单击可沿用该位置的网格颜色。按住 **Option**（Windows **Alt**）单击已有网格点可删除它。

![网格点间距与方向手柄 · 点距较大，过渡较宽 · 移近相邻点，收窄高光](./assets/result.svg)
