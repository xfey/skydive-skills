---
name: fl-studio-arpeggio-echo
title: "通道琶音器与回声延迟"
description: "在合成前把长音转成定时琶音或逐次移调的重复音符。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["琶音器", "回声延迟", "门限"]
sources:
  - title: "Image-Line · Miscellaneous channel settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_misc.htm"
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
---

# 通道琶音器与回声延迟

1. 在通道机架（**F6**）点击乐器，进入【扳手 > 琶音器】。选择方向箭头启用实时音符生成，关闭后恢复原谱播放。

2. 和弦选 Auto 时依次播放按住的音高。指定和弦从各根音构建音程，选 None 时随 Range 增加按八度跳进。

3. 右键点击 Time 选择同步间隔。Gate 改变每个生成音的长度并保持间隔。Range 指定八度范围，Repeat 控制前进前的重复次数。

![上行 → 扩展音域 · 短音长 → 间隔不变 · 回声反馈 → 逐次衰减](./assets/diagram.svg)

4. 在【回声延迟】将 # ECH 调至大于零，以拍为单位设置 Time。每次重复会再触发一个声部，长延音乐色容易叠加复音。

5. FEED 居中保持电平，向左逐次衰减，向右逐次增强。音高偏移会累加，设为 +10 音分时依次为 +10、+20、+30。

6. 原钢琴卷帘乐谱仍可编辑。如果重复声需要复制合成后的音色和原始起音，可在混音器使用音频延迟效果。
