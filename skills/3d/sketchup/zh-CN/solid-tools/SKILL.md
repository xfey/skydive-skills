---
name: sketchup-solid-tools
title: "实体工具、流形检查与切割顺序"
description: "按保留区域和切割体去留选择布尔运算。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["实体工具", "外壳", "并集", "减去", "修剪", "拆分"]
sources:
  - title: "SketchUp · 使用实体工具为复杂的 3D 形状建模"
    url: "https://help.sketchup.com/zh-cn/sketchup/modeling-complex-3d-shapes-solid-tools"
  - title: "SketchUp · Editing a Component with Solid Tools"
    url: "https://help.sketchup.com/zh-cn/sketchup/editing-component-solid-tools"
  - title: "SketchUp · Inspecting an Entity"
    url: "https://help.sketchup.com/zh-cn/sketchup/inspecting-entity"
---

# 实体工具、流形检查与切割顺序

单选闭合群组或组件，查看**实体信息**中是否显示**实体群组**或**实体组件**及体积。流形外壳每条边恰好连接两个面。

- 显示隐藏几何，检查缺面、孤边、内部隔面及仅沿一条边接触的外壳。包含嵌套群组的容器本身并非单一实体外壳。

- 选中重叠实体并右键**外壳**（轮廓，Outer Shell）可去掉内部细节。**工具 → 实体工具 → 并集**合并体积，可保留内腔。

![减去  ·  B 减 A · 拆分  ·  三个区域](./assets/controls.svg)

- **减去**（移除，Subtract）先点切割体 A，再点目标 B。结果是 B 减 A，A 消失。**修剪**（Trim）顺序相同，保留 A 供再次切割。

- **相交**只留下共有体积。**拆分**将公共区域与两侧余料分别成组。两个简单重叠实体通常得到三个可选部分。

- 传统实体工具可能把组件实例替换成群组。若切口要同步到各实例，应进入共享定义，对内部的实体执行切割。
