---
name: capcut-impact-shake
title: "位置关键帧震屏与振幅衰减"
description: "预留裁切余量，用交替减小的位置偏移在八帧内收住震动。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [震屏, 撞击感, 位置, 关键帧, 画面抖动]
sources:
  - title: "How to Add Keyframes in CapCut PC (2025) – Complete Guide"
    url: "https://www.capcut.com/resource/how-to-add-keyframes-in-capcut"
  - title: "How to Add Handheld Camera Shake in CapCut PC · Power and Profit"
    url: "https://www.youtube.com/watch?v=qRf6ouPcJDk"
  - title: "剪映入门教程：关键帧的4个使用技巧，让你的视频更高级 ·  自媒体人佬王"
    url: "https://www.youtube.com/watch?v=Dtx2h9ALyR8"
---

# 位置关键帧震屏与振幅衰减

围绕初始位置交替设置正负偏移。偏移量决定振幅，关键帧间距决定频率，逐次减小偏移可让震动衰减。

1. 在振幅最大处按 **M** 打标记。居中的 1920 × 1080 片段在 `画面 > 基础 > 位置大小` 设 **缩放 106%**，上下各预留约 32 像素。

2. 在标记前一帧给 **位置** 设 **(0, 0)**，标记处设 **(8, 24)**，下一帧设 **(−5, −15)**。

![纵向震幅从 24 像素衰减到零](./assets/curve.svg)

3. 第 **+3、+5、+8 帧** 分别设 **(3, 8)、(−2, −4)、(0, 0)**。首段保持线性，拉长最后两点间距可减慢回位。

4. 原镜头已有运镜就先 **新建复合片段**，在外层做震屏。字幕留在复合片段外，避免跟着抖。
