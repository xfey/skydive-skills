---
name: unreal-engine-widget-animation
title: "控件动画轨道与播放"
description: "为视觉属性制作动画，同时保持面板布局。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "UMG", "Widget Animation", "Play Animation"]
sources:
  - title: "Epic Games · 在虚幻引擎中制作UMG控件动画"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/animating-umg-widgets-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · UMG UI设计器快速入门"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/umg-ui-designer-quick-start-guide-in-unreal-engine?application_version=5.5"
---

# 控件动画轨道与播放

**控件蓝图 → 设计器 → 动画 → +动画**

为视觉属性制作动画，同时保持面板布局。

- 命名并选择动画以激活时间轴。从层级选择控件，通过**+轨道**添加该控件。

- 在时间0点击**渲染不透明度**或**渲染变换**旁的关键帧菱形。不透明度0隐藏像素，布局仍占位。

- 移动播放头并为平移、角度或缩放打帧。**渲染变换枢轴点**以归一化坐标确定旋转和缩放中心。

![轨道 / 关键帧 · 曲线 / 节奏 · 变换 / 运动](./assets/controls.svg)

- 展开通道编辑关键帧插值。拖动播放范围终点以包含末帧，在设计器中正向和反向预览。

- 在图表将动画变量接到 **Play Animation**。设置播放模式、速率与循环次数。0表示无限循环，恢复状态可将属性恢复为初值。
