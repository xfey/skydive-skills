---
name: obs-studio-noise-gate
title: "噪声门限的双阈值与时间"
description: "分设开关阈值，通过起效、保持和释放保留语音头尾。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["噪声门限", "打开阈值", "关闭阈值"]
sources:
  - title: "Noise Gate Filter"
    url: "https://obsproject.com/zh-cn/kb/noise-gate-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 噪声门限的双阈值与时间

噪声门在输入超过较高阈值时开启，在低于较低阈值后关闭。两个阈值间的间距可减少临界电平附近的反复开关。

1. 从`混音器`麦克风菜单打开`滤镜`，在降噪后添加`噪声门限`。用电平表比较环境底噪与最轻的说话声。

2. 底噪 −50 dB、轻声 −30 dB 时，可将`关闭阈值`设为 −42 dB，`打开阈值`设为 −35 dB。落在两者之间时取决于先前状态。

3. `起效时间`决定开门渐入速度。可从 10 ms 开始。若超过开启电平后辅音仍被吞掉，可缩短时间。

![上方信号先后跨过开启和关闭阈值，下方为门限包络](./assets/diagram.svg)

4. 低于关闭电平后，`保持时间`让门继续开启。可用 150–250 ms 跨过音节间短暂停顿。

5. `释放时间`控制保持结束后的渐弱。尾音突兀时延长释放。若讲话期间仍有噪声，应调节上游降噪。
