---
name: sketchup-inference-locks
title: "推导锁定与绘图平面"
description: "锁定方向后借用其他端点定位，或将绘图平面对齐斜面。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["推导引擎", "方向键", "直线", "平行"]
sources:
  - title: "SketchUp · 绘图基础和概念简介"
    url: "https://help.sketchup.com/zh-cn/sketchup/introducing-drawing-basics-and-concepts"
  - title: "SketchUp · 默认键盘快捷键"
    url: "https://help.sketchup.com/zh-cn/default-keyboard-shortcuts"
---

# 推导锁定与绘图平面

**开始工具栏 → 直线**（`L`）单击起笔。悬停在端点或中点，等提示出现，再移开鼠标，沿推导虚线定位。

- 出现所需推导时按住 **Shift**，线条变粗即已锁定。移至另一个顶点，将它投到锁定的线上，单击定点。

- 按 **→** 锁红轴 X、**←** 锁绿轴 Y、**↑** 锁蓝轴 Z，方向以当前绘图坐标轴为准。再按一次解除。

![→ 红 X   ·   ← 绿 Y   ·   ↑ 蓝 Z · ↓  平行于参考边](./assets/controls.svg)

- 悬停取得参考边，沿平行或垂直方向移动，按 **↓** 锁定洋红色推导。看提示区分平行与垂直。

- 使用**圆形**或**旋转**时，方向键指定平面法线。按 **↑** 得到红绿平面，锁定后再把圆心移到别的面上。

- 直线起笔后点按 **⌘**（Windows **Alt**），在线性推导全部开启、全部关闭和仅平行/垂直之间循环。仍可捕捉点。
