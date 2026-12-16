---
name: reaper-spectral-edits
title: "频谱峰值与局部频段编辑"
description: "在声谱图中定位窄频段，只在所选时段内衰减。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["频谱峰值", "声谱图", "频谱编辑", "FFT"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 154"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=154"
  - title: "REAPER Videos · Spectral Editing"
    url: "https://www.reaper.fm/videos.php#vSBO_VC9q3E"
---

# 频谱峰值与局部频段编辑

1. 选 `Options > Peaks display mode > Spectral peaks`，按主导频率为波形着色。显示方式不影响播放。

2. 要查看同时存在的频率，右键点音频对象，选 `Spectral edits > Always show spectrogram`。横向是时间，纵向向上频率升高。

3. 在目标声音处划出时间选区，选 `Spectral edits > Add spectral edit to item`。点击新框的边缘或中线显示控件。

![时间与频率](./assets/diagram.svg)

4. 拖左右边界微调时间，上下边界向内收窄频带。独听该区域可确认选中了哪些声音。

5. 降低增益形成局部陷波。调节时间与频率方向的淡变以柔化边缘。旁通该编辑，对比周围细节。

6. 右键点区域设置 FFT 大小。大窗口可分辨更接近的频率，但会在时间上摊开短促起音。小窗口更适合快速变化。
