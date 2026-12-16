---
name: sketchup-scale-flip
title: "缩放控点、精确尺寸与翻转平面"
description: "绕角点或中心调整尺寸，沿局部、父级或自定义平面镜像。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["缩放", "翻转", "镜像", "控点"]
sources:
  - title: "SketchUp · 缩放模型或模型部分"
    url: "https://help.sketchup.com/zh-cn/sketchup/scaling-your-model-or-parts-your-model"
  - title: "SketchUp · 翻转、镜像、旋转和阵列"
    url: "https://help.sketchup.com/zh-cn/sketchup/flipping-mirroring-rotating-and-arrays"
  - title: "SketchUp · 速查卡"
    url: "https://help.sketchup.com/zh-cn/quick-reference-cards"
---

# 缩放控点、精确尺寸与翻转平面

**工具 → 缩放**（比例尺，`S`）显示绿色控点。三维包围框中，角点等比缩放，边中点改变两维，面中心改变一维。

- 默认固定对侧控点。用 **⌥**（Windows **Ctrl**）改为绕中心缩放。拖动时用 **Shift** 切换等比约束。

- 单轴缩放输入 `2` 将长度加倍，输入 `500mm` 则指定最终长度。输入 `-1` 沿固定平面等大镜像，中心模式下包围框位置不变。

![单轴  ·  500 mm · 翻转复制  ·  红色平面](./assets/controls.svg)

- **编辑 → 翻转**（2023 起）显示三个彩色平面。红色反转 X、绿色反转 Y、蓝色反转 Z。单击平面原位翻转，拖动平面可按推导指定镜像位置。

- 翻转时点按 **⌥**（Windows **Ctrl**）创建镜像副本。**⌘**（Windows **Alt**）切换对象轴与父级轴。悬停于斜面可取得洋红色自定义平面。
