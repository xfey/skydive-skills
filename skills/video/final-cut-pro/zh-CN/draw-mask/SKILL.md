---
name: final-cut-pro-draw-mask
title: "绘制蒙版的控制点、切线与动画"
description: "建立闭合遮罩，分别控制轮廓变化和整体运动。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["绘制蒙版", "贝塞尔曲线", "控制点"]
sources:
  - title: "Apple · 创建复杂蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verdf1d2b15a/mac"
  - title: "Apple · 编辑贝塞尔曲线控制点"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver63278968f/mac"
  - title: "Apple · 使用关键帧激活蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vercef2b6821/mac"
  - title: "Apple · 蒙版控制"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verf8949b45e/mac"
---

# 绘制蒙版的控制点、切线与动画

直线点描述拐角，贝塞尔控制柄决定点间曲线的方向和弯曲程度。

1. 按 **⌘5** 搜索“绘制蒙版”，应用到上方片段。在视频检查器选择贝塞尔曲线。

2. 点按放置角点，放点时拖移拉出平滑切线。点按首点闭合。按住 **⌃** 点按控制点可更改类型。

![闭合贝塞尔轮廓，角点、平滑点、切线](./assets/diagram.svg)

3. 拖动切线端点改变相邻曲线。大弧段少放点，方向变化处增加控制点。

4. 轮廓变形时为“控制点”添加关键帧。在下一个形状变化显著的帧调整顶点。整体刚性运动用蒙版的“变换”控制。

5. 用“羽化”柔化边缘，用“反转蒙版”交换保留与移除区域。查看中间形状后再补关键帧。
