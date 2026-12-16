---
name: rhino-quad-remesh
title: "四边面重构密度、导向曲线与细分输出"
description: "转换细分物件前，控制四边面数量分配和边缘走向。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["QuadRemesh", "导向曲线", "细分物件", "对称轴", "自适应大小"]
sources:
  - title: "McNeel · Rhino 8 · QuadReMesh"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/quadremesh.htm"
  - title: "McNeel · Rhino 8 · ToNURBS"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/tonurbs.htm"
---

# 四边面重构密度、导向曲线与细分输出

用**网格 → 编辑工具 → 以四边面重构网格** `_QuadRemesh`，打开预览。目标数量是近似值。

- 用**目标四边面数量**控制总量，或用**目标边缘长度**指定实际尺寸。**自适应大小**从 0 的均匀分布到 100 的按曲率集中。

- **检测硬边**按 30° 折角阈值识别。扫描网格噪声多时可关闭。**对称轴**按选定轴在边框方块中间建立对称平面。

![四边面重构密度、导向曲线与细分输出 · 均匀 / 自适应 / 导向曲线](./assets/controls.svg)

- 在输入表面指定**导向曲线**。**近似**引导方向，**创建环形边缘**控制环状走向，**创建回路边缘**对导向曲线的跟随最强。

- 勾选**转换为细分物件**直接进行光滑编辑。**内插点细分**使极限曲面通过网格顶点，关闭时以网格为控制网。
