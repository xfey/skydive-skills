---
name: libreoffice-impress-motion-paths
title: "动作路径与平滑变形替代方法"
description: "沿可编辑路径移动对象，区分位置运动与形状插值。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Impress", "动作路径", "Morph", "动画"]
sources:
  - title: "为演示文稿幻灯片中的对象设置动画"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/guide/animated_objects.html"
  - title: "「动画」面板"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/01/06060000.html"
  - title: "交叉淡入淡出两个对象"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/cross_fading.html"
---

# 动作路径与平滑变形替代方法

Impress 25.x/26.x 没有内置的 Morph 平滑变形过渡。要在同一页模拟移动，选中对象并打开`视图 > 动画`。

1. 在**动作路径**中添加效果。选用预设或绘制自定义曲线，绘制的线会成为运动轨迹。

2. 选中路径覆盖线可移动或缩放，双击可编辑节点。连续路径的首尾应对齐以避免跳动。

![起点 · 动作路径 · 终点](./assets/impress-motion-paths.svg)

3. 设置时长及相对上一效果的启动方式。模拟外形替换时，可让原对象淡出，同时让另一对象淡入。

4. Draw 的`形状 > 交叉淡出淡入`可生成静态中间形状，再带入 Impress。
