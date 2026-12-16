---
name: final-cut-pro-speed-ramps
title: "切割速度分段与速度斜坡"
description: "创建可以分别调节转场的变速片段。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["切割速度", "速度转场", "重新定时编辑器"]
sources:
  - title: "Apple · 创建变速效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver95783cbbc/mac"
  - title: "Apple · 添加速度转场"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver41a2cd3ae/mac"
  - title: "Apple · 还原速度变化"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver15f864aa/mac"
---

# 切割速度分段与速度斜坡

速度边界分割重新定时栏，时间线片段仍是一个整体。

1. 选中片段并按 **⌘R**。将浏览条依次放到两个边界，按 **⇧B**（切割速度）得到三个分段。

2. 打开中段的速率菜单，选 50%。两端保持 100%。拖动分段控制柄微调速率。

![速率随项目时间的变化，减速、加速、时间](./assets/diagram.svg)

3. 启用“重新定时 > 速度转场”。向两边拉开阴影转场栏的边缘可延长加速或减速过程。

4. 连按前一速度分段的最后一帧。取消选择“速度转场”，只让此处速度突变。

5. 正放与倒放分段之间无法添加速度转场。可在换向处插入静止分段或直接换向。
