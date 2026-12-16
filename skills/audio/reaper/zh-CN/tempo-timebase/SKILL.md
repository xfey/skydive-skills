---
name: reaper-tempo-timebase
title: "速度标记、拍号与音频时间基准"
description: "速度变化时，决定音频跟随拍点还是固定在绝对时间。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["时间基准", "速度图", "拍号", "BPM"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 200"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=200"
  - title: "REAPER Videos · Creating a Tempo Map"
    url: "https://www.reaper.fm/videos.php#sjT9WuC1Zc0"
---

# 速度标记、拍号与音频时间基准

1. 按 **⌥Return**（**Alt+Enter**）打开 `File > Project settings…`。对象、包络和标记的时间基准与速度包络的时间基准分别设置。

2. 音频选 `Time` 时按秒固定起点与时长。按自由演奏建立速度图时，可将参考录音固定在此基准。

3. `Beats (position only)` 让起点跟随拍点，音频时长不变。`Beats (position, length, rate)` 还会改变播放速率。

![速度加倍时的音频](./assets/diagram.svg)

4. 按 **F2** 在 `Item timebase` 覆盖单个对象的设置。`Beats (auto-stretch at tempo changes)` 用伸缩标记适应音频内部的速度跳变。

5. 定位光标，按 **⇧C**（**Shift+C**）打开 `Edit Tempo/Time Signature Marker`。填写 BPM，或勾选 `Set time signature` 在小节线更换拍号。

6. 双击前一个速度标记，勾选 `Gradually transition tempo to next marker` 建立渐变。关闭时保持当前速度直到下一个标记。
