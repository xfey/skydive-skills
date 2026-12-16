---
name: sketchup-component-files
title: "组件另存、重新加载与替换"
description: "从 SKP 文件更新共享定义，同时保留实例位置。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["另存为", "重新加载", "替换选定项", "SKP"]
sources:
  - title: "SketchUp · Sharing Components"
    url: "https://help.sketchup.com/zh-cn/sketchup/sharing-components"
  - title: "SketchUp · Entity Context Menus"
    url: "https://help.sketchup.com/zh-cn/context-menu-items-entities"
  - title: "SketchUp · Changing a Single Component Instance"
    url: "https://help.sketchup.com/zh-cn/sketchup/changing-single-component-instance"
  - title: "SketchUp · Replacing Components"
    url: "https://help.sketchup.com/zh-cn/sketchup/replacing-components"
---

# 组件另存、重新加载与替换

右键关闭的组件 → **另存为**（新版菜单 **Save Out → To Device**），把定义写成独立 SKP。文件使用组件自己的原点。

- 编辑外部文件时保持坐标轴和插入点一致。即使尺寸未变，原点偏移也会导致所有替换实例错位。

- 在主模型右键实例 → **重新加载**，选择修改后的 SKP。该操作明确替换模型内定义，单独保存外部 SKP 不会更新主模型。

![另存为  ·  局部原点 · 重新加载  ·  关联实例](./assets/controls.svg)

- 关联实例保留各自的位置、旋转和缩放系数。原先放大两倍的实例会把新几何体也放大两倍。

- 只替换一个实例时先**创建唯一**。若目标定义已载入，先选待替换实例，再到**组件 → 模型中**右键目标缩略图，选**替换选定项**。
