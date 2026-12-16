---
name: gimp-gradient-map
title: "渐变映射的明暗着色"
description: "按像素亮度分配渐变颜色，不受画面坐标影响。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["渐变映射", "像素强度", "颜色渐变", "映射色调", "绘画文字"]
sources:
  - title: "GIMP 3.0 — Gradient Map"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-gradmap.html"
  - title: "GIMP 3.0 — Gradients Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-gradient-dialog.html"
---

# 渐变映射的明暗着色

渐变填充沿线段或形状分布，渐变映射按各像素强度查色。

`颜色 > 映射 > 渐变映射`

1. 先在`窗口 > 可停靠对话框 > 渐变`选渐变。命令会立即使用当前资源。
2. 左侧设暗端颜色，右侧设亮端颜色，中间附近加第三个色标控制中间调。
3. 在再制的 RGB 图层执行映射。原有阴影和高光决定颜色出现的位置。

![像素强度 · 颜色渐变 · 映射色调](./assets/diagram.svg)

4. 大幅改明暗前提高工作精度可减轻色带。移动色标后在干净来源重新映射以调整分区。
5. 降低映射层不透明度可减弱效果。用蒙版在局部保留原色。
