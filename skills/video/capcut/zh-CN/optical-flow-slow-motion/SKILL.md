---
name: capcut-optical-flow-slow-motion
title: "智能补帧的光流法与帧混合"
description: "按源帧率计算无需补帧的慢放下限，用运动边缘比较两种补帧模式。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [智能补帧, 光流法, 帧混合, 慢动作, 帧率]
sources:
  - title: "CapCut PC Optical Flow Tutorial: Smooth Slow Mo Method Explained · GraphixGrove"
    url: "https://www.youtube.com/watch?v=IRbqObj8ojI"
  - title: "剪映视频变速后卡顿？一键开启“智能补帧”光流法，慢动作也能丝滑流畅 · AI研习课堂"
    url: "https://www.youtube.com/watch?v=oLywjUpT3Fk"
  - title: "【剪映进阶课】常规变速和智能补帧 · 老张爱叨叨"
    url: "https://www.youtube.com/watch?v=RzH01uQDqjw"
---

# 智能补帧的光流法与帧混合

时间线帧率除以源帧率，即每个输出帧对应一个原帧时的倍速。以 **30 ÷ 60 = 0.5 倍** 为例，再慢就要重复原帧或补帧。

1. 先按 **Cmd+B**（Windows **Ctrl+B**） 单独切出动作段。打开 `变速 > 常规变速`，设 **0.25 倍**，一秒原片现在占四秒。

2. 勾选 **智能补帧**，选择 **光流法**，按相邻帧运动估算中间位置。等运算完成后按 **← / →** 逐帧检查。

![同一缺帧位置的三种处理方式](./assets/comparison.svg)

3. 改用 **帧混合** 比较。该模式叠加相邻画面，可能出现半透明双边。遮挡边缘出现扭曲，常见于光流估算误差。

4. 两种模式都有瑕疵时，将问题区间单独切开，关补帧并恢复 **0.5 倍**。微调邻段时长，保持原定结束位置。
