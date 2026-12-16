---
name: ableton-live-delay
title: "Delay 时间切换与立体声回授"
description: "设置同步回声和左右交替，控制改变延迟时间时的音高行为。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Delay", "回授", "Ping Pong"]
sources:
  - title: "Ableton · Live 12 · Live 音频效果器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-audio-effect-reference/#delay"
---

# Delay 时间切换与立体声回授

【音频效果器 > Delay】的左右声道各有独立延迟时间。开启立体声链接后两侧共用左侧设置。

1. `Sync` 以十六分音符计数。**3** 为附点八分，**4** 为四分。`Time` 改用毫秒。

2. `Feedback` 将输出送回输入产生多次回声。`Ping Pong` 使延迟信号在左右声道交替。

3. 在滤波显示区横向拖动调整频率，纵向拖动调整带宽。设置 LFO 速率和调制深度让回声随时间变化。

![回声时序与切换](./assets/diagram.svg)

4. 自动化延迟时间时，`Repitch` 连带改变音高，`Fade` 在新旧时间间交叉淡化，`Jump` 立即跳转，接缝可能出现咔哒声。

5. 插入轨道时用 `Dry/Wet` 混合干湿声。专用返送轨道上设为 **100%**，让发送量只控制回声电平。
