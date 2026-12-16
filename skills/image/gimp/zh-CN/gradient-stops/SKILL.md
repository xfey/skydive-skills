---
name: gimp-gradient-stops
title: "渐变色标、中点与混合空间"
description: "在提交填充前直接在画布上编辑颜色过渡。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["渐变", "色标", "中点", "RGB", "CIE Lab"]
sources:
  - title: "GIMP 3.0 — 梯度"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-gradient.html"
  - title: "GIMP 3.0 — Gradients Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-gradient-dialog.html"
---

# 渐变色标、中点与混合空间

色标定义颜色，中点决定两端颜色在何处等量混合。

`工具 > 绘画工具 > 渐变`，快捷键 **G**

1. 关闭即时模式，选渐变并从起点拖到终点。拖动时按 **Cmd**（Windows/Linux 为 **Ctrl**）按 15° 步进约束角度。
2. 在色标之间单击线段加点。选中控制柄编辑颜色或输入 0 到 100 的精确位置。
3. 拖中点改变过渡分布。向起点移动会提早达到等量混合。

![端点 · 色标 · 径向形状](./assets/diagram.svg)

4. 比较线性 RGB、感知 RGB 和 CIE Lab 混合。改用径向形状后拖动长度代表半径。
5. 按 **Enter** 渲染。图层只存最终像素，需复用时另外保存自定义渐变资源。
