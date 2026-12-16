---
name: final-cut-pro-object-tracker
title: "对象跟踪器分析与叠层偏移"
description: "让效果或叠层跟随运动，并在不移动跟踪区域的情况下调整偏移。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["对象跟踪器", "点云", "变换"]
sources:
  - title: "Apple · 将效果跟踪到移动对象"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver02684fa6a/mac"
  - title: "Apple · 将图像或其他片段跟踪到移动对象"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver2a942843b/mac"
  - title: "Apple · 偏移跟踪效果的位置"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver53e581cac/mac"
  - title: "Apple · 更改跟踪分析方法"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver8d533c36e/mac"
---

# 对象跟踪器分析与叠层偏移

跟踪效果会得到运动形状蒙版，跟踪字幕则由运动数据驱动变换。

1. 按 **⌘5** 将效果拖到检视器目标上。若出现磁性蒙版高亮，拖移期间按住 **⌘** 切换为跟踪器。

2. 若要叠加字幕或图像，将其拖到对象上。缩放跟踪框以包围稳定细节。点按“分析”或单向箭头。

![叠层保持固定偏移，参考帧、后续帧、叠层](./assets/diagram.svg)

3. 选中叠层，按 **⇧T** 并点按检视器上方的“变换”来设置偏移。只跟随位置时，在跟踪器菜单中关闭旋转和缩放。

4. 在“视频检查器 > 跟踪器 > 分析方法”中，可识别对象用“机器学习”，有纹理的平面用“点云”。更换方法后还原跟踪器并重新分析。
