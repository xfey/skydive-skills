---
name: audacity-pitch-tempo
title: "音高、速度与滑动拉伸"
description: "选择单独或联动改变音高和时长，设置连续变化或极长拉伸。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["改变音高", "改变速度", "变速并变调", "滑动拉伸", "Paulstretch"]
sources:
  - title: "Audacity Manual · Change Pitch"
    url: "https://manual.audacityteam.org/man/change_pitch.html"
  - title: "Audacity Manual · Change Speed and Pitch"
    url: "https://manual.audacityteam.org/man/change_speed.html"
  - title: "Audacity Manual · Change Tempo"
    url: "https://manual.audacityteam.org/man/change_tempo.html"
  - title: "Audacity Manual · Sliding Stretch"
    url: "https://manual.audacityteam.org/man/sliding_stretch.html"
  - title: "Audacity Manual · Paulstretch"
    url: "https://manual.audacityteam.org/man/paulstretch.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 音高、速度与滑动拉伸

`效果器 > 音高与速度` 下的处理器会渲染选区。需要反复调整片段时用 `编辑 > 音频片段 > 音高和速度`。

1. `改变音高` 保持时长。移调 n 个半音将频率乘以 2^(n/12)，升 12 个半音即翻倍。

2. `改变速度` 保持音高。`改变百分比` = 100 ×（新 BPM ÷ 原 BPM − 1）。从 100 到 125 BPM，10 秒缩为 8 秒。

3. `变速并变调` 联动两者。`速率倍数` 取 2 会让时长减半、音高升八度。

![改变音高 升 12 半音 · 10 秒，改变速度 +25% · 8 秒，变速并变调 ×2 · 5 秒](./assets/diagram.svg)

4. `滑动拉伸` 在 `起始速度改变（%）` 和 `终点速度改变（%）` 间渐变。独立设定首尾音高偏移可生成滑音。

5. `Paulstretch` 用 `拉伸系数` 做极长拉伸。减小 `时间分辨率(秒)` 可保留更多节奏细节。大窗会把起音扩散成持续音。
