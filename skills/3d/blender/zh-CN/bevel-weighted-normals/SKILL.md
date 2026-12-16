---
name: blender-bevel-weighted-normals
title: "倒角限定方式、面强度与加权法向顺序"
description: "按夹角限定倒角边，用面强度控制平滑着色时相邻原面的法向权重。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["倒角", "加权法向", "面强度", "硬表面"]
sources:
  - title: "Blender 4.5 · 倒角修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/generate/bevel.html"
  - title: "Blender 4.5 · 加权法向修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/normals/weighted_normal.html"
  - title: "CrossMind · Bilibili 课程笔记《7天入门Blender》 — Day 3 修改器"
    url: "https://github.com/1DoubleHelix/7day-blender-practice"
---

# 倒角限定方式、面强度与加权法向顺序

倒角生成几何，加权法向读取结果面拐，只改着色，顶点位置不变。

- 物体模式按 **Ctrl+A → 缩放** 应用缩放，再按 **F3 → 平滑着色**。布尔切口放在修边修改器之前。

- 在`修改器 → 添加修改器 → 倒角`选 **边**，**限定方式 → 角度** 设 **30°**，只处理超过阈值的转折。可试 **量 2 mm、段数 3**，开启 **钳制重叠**。

- 在`倒角 → 着色`中把 **面强度** 设为 **受影响的**。倒角两侧的原始面标为强，新生成的面强度较低。

![修改器从上往下计算 · 布尔 / 切割 · 倒角 / 2 mm × 3 段 · 加权法向 / 末尾](./assets/setup-stack.svg)

- 在倒角下方添加 **加权法向**。权重模式选 **面的面积**，**权重 50**，勾选 **面影响** 读取面强度。

- 打开 **保持锐边** 保留法向分离。按面积加权时，权重高于 **50** 会进一步放大大面的影响。

- 若窄槽附近导致整体倒角变小，检查槽边的短边。移动切割体或减小倒角量，让局部间隙容得下两侧倒角。

![倒角处的着色 · 平均法向 · 大面优先](./assets/result-normals.svg)
