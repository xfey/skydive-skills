---
name: obs-studio-source-visibility-transitions
title: "源的显示与隐藏转场"
description: "为同一场景项分别配置入场和退场效果，保持当前场景持续输出。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["显示转场动画", "隐藏转场动画", "时长"]
sources:
  - title: "Sources Guide"
    url: "https://obsproject.com/zh-cn/kb/sources-guide"
  - title: "OBS Studio · obs-transitions · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-transitions/data/locale/zh-CN.ini"
---

# 源的显示与隐藏转场

显示与隐藏转场跟随场景项的眼睛开关。可以只让一层运动，下面的画面继续播放。

1. 右击`源`中的项目，在`显示转场动画`选`淡入淡出`，将`时长`设为 200 ms，得到短暂入场。

2. 单独打开`隐藏转场动画`。`幻灯片`产生位移，`淡入淡出`改变透明度。400 ms 的退场时间是上述入场的两倍。

3. 点击眼睛，或到`设置 > 快捷键`为该项分配显示和隐藏动作。两次动作的间隔决定中间停留时间。

![200 毫秒入场，停留后用 400 毫秒退场](./assets/diagram.svg)

4. 把效果设在群组或嵌套场景项上，可令多层同步进退。同一源的其他放置保留各自设置。

5. 任一方向选`无`即可立即切换该方向。整场景切换仍由`转场动画`停靠窗口控制。
