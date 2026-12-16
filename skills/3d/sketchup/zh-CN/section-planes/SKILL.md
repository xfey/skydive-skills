---
name: sketchup-section-planes
title: "剖面位置与嵌套活动剖切"
description: "控制剖切方向、可见性和多个剖面同时生效的范围。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["剖面", "激活剖切", "对齐视图", "反转"]
sources:
  - title: "SketchUp · Creating and Using Section Planes"
    url: "https://help.sketchup.com/zh-cn/sketchup/slicing-model-peer-inside"
  - title: "SketchUp · 创建场景"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-scenes"
  - title: "SketchUp · Customizing Modeling Settings to Complement a Style"
    url: "https://help.sketchup.com/zh-cn/sketchup/customizing-modeling-settings-complement-style"
---

# 剖面位置与嵌套活动剖切

**工具 → 剖面**（截平面）在当前编辑环境放置剖切面。退出所有群组可剖切整个模型，进入某个群组则只剖切其内容。

- 悬停在面上按住 **Shift** 锁定方向。**↑** 让法线沿蓝轴，形成水平剖切。**→** 红轴与 **←** 绿轴用于竖剖。单击放置并命名。

- 用**移动**（`M`）选剖面，沿法线输入位移。右键**反转**切换保留侧，**对齐视图**使视线垂直剖面。

![父级  ·  整体剖切 · 嵌套  ·  局部第二剖切](./assets/controls.svg)

- 双击剖面或右键**激活剖切**。每个编辑环境只有一个活动剖切。父级剖面与嵌套群组内的剖面可同时生效。

- **视图 → 剖面**控制平面框与控点，**视图 → 剖切**控制剖切效果。出图时可隐藏剖面框，仍保留剖切。

- 场景中保存**活动剖面**可恢复各级活动剖切。若剖切显示或填充也需随场景切换，再保存**样式和雾效**。
