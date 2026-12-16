---
name: blender-boolean-panel-cutouts
title: "布尔运算的操作对象、解算器与交线清理"
description: "按保留区域选择差集、并集或交集，在后续倒角前处理重合边界。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["布尔", "差集", "切割体", "硬表面", "拓扑清理"]
sources:
  - title: "Blender 4.5 · 布尔修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/generate/booleans.html"
  - title: "Blender 4.5 · 倒角修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/generate/bevel.html"
  - title: "CrossMind · Bilibili 课程笔记《7天入门Blender》 — Day 3 修改器"
    url: "https://github.com/1DoubleHelix/7day-blender-practice"
---

# 布尔运算的操作对象、解算器与交线清理

差集从当前网格扣除操作对象，并集合并体积，交集仅保留共有体积。

- 两物体都应用缩放。分别进编辑模式，全选后按 **Shift+N** 重新计算外侧。切到顶点模式，取消全选，再按 **F3** 搜索 **非流形** 查找破口。

- 在`修改器 → 添加修改器 → 布尔`中，单个操作对象选 **物体**，多个用 **集合**。交线清晰时 **浮点** 速度较快，重叠面用 **准确**，封闭流形网格可用 **流形**。

- 在切割体的`物体属性 → 视图显示 → 显示为`选择 **线框**。在大纲视图关闭它的相机图标，避免渲染出切割体实体。

![交线剖面 · 顶面共面 · 切割体穿出表面](./assets/setup-cut.svg)

- 做 **差集** 时让切割体穿过表面。相切处可能只剩零宽接触，先错开边界再调容差。

- 出现重复点时，进入对应源物体的编辑模式，选接缝，按 **M → 按距离**，阈值小于要保留的最窄缝隙。

- **倒角** 排在布尔下方才能处理新交线。出现夹痕时先停用倒角，找出交线上的短边。

![修改器顺序 · 封闭的源网格 · 差集 / 准确 · 倒角 / 0.5 mm](./assets/result-stack.svg)
