---
name: obs-studio-sidechain-ducking
title: "麦克风侧链闪避"
description: "用麦克风驱动压缩检测，仅在讲话时压低独立背景源。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["压缩器", "闪避目标", "Ducking"]
sources:
  - title: "Compressor Filter"
    url: "https://obsproject.com/zh-cn/kb/compressor-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 麦克风侧链闪避

压缩器应放在需要被压低的声音上。侧链提供检测电平，仍保留自身的音频路径。

1. 让讲话声和背景声分占`混音器`中的两行。在**背景声**行打开`滤镜`并添加`压缩器`。

2. 将`闪避目标`设为麦克风。若选已混合的桌面声音，无关声音也会触发闪避。

3. 可将`阈值`设为 −24 dB，`比率`设为 4∶1。麦克风稳定在 −12 dB 时超出阈值 12 dB，背景声约降低 **9 dB**。

![麦克风触发背景声衰减 9 dB，释放时间为 300 毫秒](./assets/diagram.svg)

4. `起始时间`可从 10 ms 开始，`释放`从 300 ms 开始。较快起效能为首字让位，较慢释放可跨过字间停顿。

5. `输出增益`留在 0 dB 可保持空闲电平。环境声误触发时提高阈值，轻声不触发时降低阈值。
