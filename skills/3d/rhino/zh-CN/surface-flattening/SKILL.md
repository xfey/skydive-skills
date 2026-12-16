---
name: rhino-surface-flattening
title: "可展开曲面摊平与双曲面压平"
description: "根据高斯曲率选择摊平方法并控制允许的变形。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["CurvatureAnalysis", "UnrollSrf", "Squish", "SquishBack", "摊平可展开的曲面", "压平双曲面"]
sources:
  - title: "McNeel · Rhino 8 · UnrollSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/unrollsrf.htm"
  - title: "McNeel · Rhino 8 · Squish"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/squish.htm"
  - title: "McNeel · Rhino 8 · Curvature"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/curvature.htm"
---

# 可展开曲面摊平与双曲面压平

柱面片可以等长展开。双向弯曲的曲面摊平时通常会改变长度或面积。

- 用**曲率分析** `_CurvatureAnalysis` 的**高斯**样式查看接近零的可展开区域，再判断接缝是否允许展开。

- 在**曲面 → 展开曲面**用**摊平可展开的曲面** `_UnrollSrf`。先选曲面，再选需要随之展开的面上曲线或点。

![可展开曲面摊平与双曲面压平 · 摊平可展开的曲面 / 压平双曲面](./assets/controls.svg)

- **炸开**分离各面片，**标签**在原面与平面片上标出对应边。设置**面积差异公差**可提示展开偏差。

- 用**压平双曲面** `_Squish` 的**变形**偏向延展或收缩。**维持边界**限制周长改变。查看面积与长度报告后，可用**压平曲线和点** `_SquishBack` 把新画轮廓映回原面。
