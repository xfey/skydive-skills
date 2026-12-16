---
name: blender-boolean-panel-cutouts
title: "用非破坏性布尔开槽并清理碎面"
description: "保留可移动的切割体，从源网格消除重面与窄边，再对切口倒角。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# 用非破坏性布尔开槽并清理碎面

盲槽用封闭切割体。让顶面穿出面板，底面决定槽深。

1. 两物体都应用缩放。分别进编辑模式，全选后按 **Shift+N** 重新计算外侧。切到顶点模式，取消全选，再按 **F3** 搜索 **非流形** 查找破口。
2. 给面板添加`修改器 → 布尔`，选 **差集**，操作对象选 **物体**，吸取切割体。遇到重叠几何时选 **准确** 解算器。
3. 在切割体的`物体属性 → 视图显示 → 显示为`选择 **线框**。在大纲视图关闭它的相机图标，避免渲染出切割体实体。

![盲槽剖面 · 顶面共面 · 切割体穿出表面](./assets/setup-cut.svg)

4. 让相切的切割面避开原有边线。要打通孔，就让切割体两端都穿出外壳。
5. 出现重复点时，进入对应源物体的编辑模式，选接缝，按 **M → 按距离**，阈值小于要保留的最窄缝隙。
6. 把 **倒角** 放在布尔之后，10 厘米零件可先试 **0.5 毫米**。拐角出现夹痕时暂时关闭倒角，找到过短的交线后调整切割体位置。

![可编辑面板 · 封闭的源网格 · 差集 / 准确 · 倒角 / 0.5 mm](./assets/result-stack.svg)
