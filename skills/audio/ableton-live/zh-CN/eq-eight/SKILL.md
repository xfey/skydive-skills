---
name: ableton-live-eq-eight
title: "EQ Eight 立体声模式与频段监听"
description: "编辑共用或独立曲线，单听频段，整体缩放带增益的滤波器。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["EQ Eight", "中侧", "监听"]
sources:
  - title: "Ableton · Live 12 · Live 音频效果器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-audio-effect-reference/#eq-eight"
---

# EQ Eight 立体声模式与频段监听

加载【音频效果器 > EQ Eight】。双击频谱展开显示区域，同时查看八个滤波器。

1. `Mode` 中 `Stereo` 用一条曲线处理双声道，`L/R` 分开处理左右声道，`M/S` 分开处理中间与两侧信号。

2. 用 `Edit` 切换活动曲线。水平拖动调整 `Freq`，垂直拖动调整 `Gain`。按住 **⌥**（**Alt**）拖动调整 `Q`。

3. 低切、陷波和高切的垂直拖动直接改变 Q。框选多个滤波点可同时调整。

![频率从左到右升高](./assets/diagram.svg)

4. 点击耳机图标启用【监听】，按住滤波点单听该频段。开启 `Adaptive Q` 后，提升或衰减越大，带宽越窄。

5. `Scale` 统一缩放带增益参数的频段，不影响低切、高切和陷波。用全局 `Gain` 匹配输出电平。
