---
name: blender-rigify-weight-cleanup
title: "Rigify 元骨骼、自动权重与形变组规格化"
description: "对齐静置骨骼，绑定生成的骨架，只规格化参与网格形变的顶点组。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["Rigify", "骨架", "自动权重", "权重绘制", "蒙皮"]
sources:
  - title: "Blender 4.5 · 基础用法"
    url: "https://docs.blender.org/manual/zh-hans/4.5/addons/rigging/rigify/basics.html"
  - title: "Blender 4.5 · 骨架形变父级"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/armatures/skinning/parenting.html"
  - title: "Blender 4.5 · 编辑权重绘制"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/weight_paint/editing.html"
  - title: "Blender 4.5 · 选项"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/weight_paint/tool_settings/options.html"
  - title: "Grant Abbitt · Blender Character Creator for Video Games"
    url: "https://www.gamedev.tv/courses/blender4-character-creator"
---

# Rigify 元骨骼、自动权重与形变组规格化

元骨骼定义静置位置，生成的绑定提供姿态控制器与形变骨骼。

- 在`编辑 → 偏好设置 → 插件`启用 **Rigify**。物体模式按 **Shift+A → 骨架 → Rigify 元骨骼** 选择合适的元骨骼。绑定前应用网格与骨架的缩放。

- 在 **编辑模式** 对齐关节中心，略微弯曲以确定 IK 方向。回物体模式，在骨架数据点 **生成绑定**，隐藏元骨骼。

- 先选网格，按住 Shift 最后选生成的骨架，按 **Ctrl+P → 附带自动权重**。网格的骨架修改器应指向生成的骨架。

![绑定顺序 · 编辑模式 / 调整元骨骼 · 物体模式 / 生成绑定 · 网格 → rig / Ctrl+P](./assets/setup-stack.svg)

- 在姿态模式转动控制器，切回物体模式选网格，查看对应的 **DEF-** 形变顶点组。

- 打开 **权重绘制 → 选项 → 自动规格化**，用权重 **0** 清除误影响，低强度平滑相邻环线间的过渡。

- 执行 **权重 → 全部规格化**，子集选 **形变姿态骨骼**，关闭 **锁定活动项**。已锁定的组会保留总权重 1 中原有的份额。

![形变权重过渡 · 突变 · 多圈渐变](./assets/result-weights.svg)
