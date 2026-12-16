---
name: fl-studio-sampler-time
title: "采样器音高与时间模式"
description: "按拍设置采样时长，独立调整音高、长度与实时共振峰。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["采样器", "重采样", "Stretch Pro", "e3 Generic"]
sources:
  - title: "Image-Line · Sampler Channel"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_sampler.htm"
  - title: "Image-Line · Audio Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_audioclip.htm"
---

# 采样器音高与时间模式

1. 在通道机架（**F6**）点击采样器通道，打开采样页的【时间拉伸】。右键点击 TIME，为整段采样指定拍数或小节数。

2. 将 TIME 重置为（无）恢复原时长。MUL 按比例改变目标长度，拉伸模式下 PITCH 可独立移调。

3. 【重采样】将播放速度与音高关联。速度加倍时，时长减半，音高升高一个八度。

![重采样 → 升调时缩短 · 拉伸 → 时长不变 · 专业拉伸 → 共振峰可调](./assets/diagram.svg)

4. 【拉伸】实时运算。设定拍长即可跟随速度变化，也可用不同琴键触发等长的采样。

5. 【专业拉伸】增加共振峰控制。保持音高不变并调整共振峰，可改变听感上的声道大小，保留演唱音程。

6. 固定速度下可用 e3 Generic 进行通用离线处理。更改音高或时长会重新计算，连续速度自动控制宜用实时拉伸。
