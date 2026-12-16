---
name: sketchup-snaps
title: "捕捉点的位置与方向"
description: "创建可重复使用的装配捕捉点，让群组移动到位时自动转向。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["捕捉点", "对齐方向", "旋转控点", "移动"]
sources:
  - title: "SketchUp · Snaps"
    url: "https://help.sketchup.com/zh-cn/sketchup/snaps"
  - title: "SketchUp · 移动实体"
    url: "https://help.sketchup.com/zh-cn/sketchup/moving-entities-around"
  - title: "SketchUp · 翻转、镜像、旋转和阵列"
    url: "https://help.sketchup.com/zh-cn/sketchup/flipping-mirroring-rotating-and-arrays"
---

# 捕捉点的位置与方向

进入群组或组件编辑状态，右键 → **创建/编辑捕捉点**（Make/Edit Snaps）。捕捉点保存连接位置与朝向，同一对象可设多个点以适应不同安装位置。

- 捕捉中点、圆心或交点，单击放置圆盘。中心点是连接位置，圆盘正面是实际贴合的一侧。

- 用旋转控点指定**对齐方向**，控制圆盘贴合目标时的转角。中心正确但方向设错时，对象仍可能多转四分之一圈。

![中心与对齐控点 · 移动  ·  捕捉点贴合](./assets/controls.svg)

- 用**移动**（`M`）抓住关闭对象上的捕捉点，移近另一个捕捉点、面或边。预览方向正确时单击放置。

- 在**创建/编辑捕捉点**中点按 **⌥**（Windows **Ctrl**）切换修改或删除。修改模式下悬停并按 **⌘**（Windows **Alt**）可反转朝向。

- 进入对象后用**选择**显示内部捕捉点。可像其他内部实体一样移动或复制，修改定义会同步影响其他实例。
