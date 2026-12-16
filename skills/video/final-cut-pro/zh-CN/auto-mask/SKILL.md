---
name: final-cut-pro-auto-mask
title: "自动蒙版类型与边界控制"
description: "选择识别出的区域或面部特征，细化边界。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "12.3+"
category: video
lang: zh-CN
os: [macos]
tags: ["自动蒙版", "智能蒙版", "面部特征"]
sources:
  - title: "Apple · 使用自动蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver6c261d07c/mac"
  - title: "Apple · 将自动蒙版添加到视频效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver722466c60/mac"
  - title: "Apple · 使用自动蒙版或磁性蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver574fc632c/mac"
  - title: "Apple · Final Cut Pro 发布说明"
    url: "https://support.apple.com/zh-cn/102825"
---

# 自动蒙版类型与边界控制

从 12.3 起，蒙版按类型选择。需要手动引导轮廓时可用磁性蒙版。

1. 选择片段并选“修改 > 添加自动蒙版”（**⌃⌘K**）。若只限制单个效果，在视频检查器该效果旁选“添加智能蒙版 > 自动蒙版”。

2. 将指针移到检视器中检测到的对象或特征上并点按。在检查器中更改“类型”可选择其他类别。

![边界位置与柔和度，收缩、展开、模糊](./assets/diagram.svg)

3. 用“收缩/展开”将边界内移或外推。调“侵蚀”改变羽化偏向，保持边缘位置。

4. 调“模糊”使过渡变柔。多个蒙版重叠时，分别设定高亮标记颜色以区分各区域。

![同一遮罩，左侧为硬边，右侧为羽化边缘](./assets/comparison.png)
