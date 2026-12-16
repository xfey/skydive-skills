---
name: blender-graph-editor-cycles
title: "曲线编辑器制作循环升降动画"
description: "用贝塞尔控制柄消除过冲，通过函数曲线循环避免重复播放首尾帧。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["曲线编辑器", "函数曲线", "循环", "自动钳制", "动画"]
sources:
  - title: "Blender 4.5 · 编辑函数曲线"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/graph_editor/fcurves/editing.html"
  - title: "Blender 4.5 · 函数曲线修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/graph_editor/fcurves/modifiers.html"
---

# 曲线编辑器制作循环升降动画

24 帧/秒下，一秒升降循环在第 1、25 帧设相同值，实际播放第 1–24 帧。

1. 在 **N → 条目** 悬停 **位置 Z**，分别在第 **1、13、25** 帧设 **0、2、0 m**，每次按 **I** 插帧。
2. 打开 **曲线编辑器**，选 **Z 位置**，按 **Home** 显示全部关键帧，选中三个点。按 **T → 贝塞尔**，再按 **V → 自动钳制**。
3. 查看第 13 帧峰顶，水平切线让换向更柔和。需要匀速活塞突然反向时改用 **T → 线性**。

![升降曲线 · 线性 · 贝塞尔 · 自动钳制](./assets/setup-curve.svg)

4. 激活曲线，打开`N → 修改器 → 添加修改器 → 循环`，前后均选重复运动，将循环放在修改器首位。
5. 播放范围扩到 **1–72** 看三次升降，峰值应在 **13、37、61**。第 73 帧与起点相同，所以截止到 72。
6. 若传送带要持续前进，给位移单独做一条首尾值不同的线性曲线，循环方式选带偏移的重复，让每轮从上次终点继续。

![循环方式 · 重复运动 · 带偏移重复](./assets/result-repeat.svg)
