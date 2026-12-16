---
name: obs-studio-limiter-headroom
title: "限幅上限与混音余量"
description: "在处理链末端限制单源峰值，并为推子增益与多源叠加留出余量。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["限幅", "阈值", "真峰值 (更高的 CPU 使用率)"]
sources:
  - title: "Limiter Filter"
    url: "https://obsproject.com/zh-cn/kb/limiter-filter"
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/zh-cn/kb/audio-mixer-guide"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 限幅上限与混音余量

源限幅器约束所在节点的峰值。后续增益和其他源仍可能抬高最终混音。

1. 在`混音器`的源菜单中选`滤镜`。把`限幅`放在均衡、压缩和增益下方，让这些处理先进入限幅器。

2. 将`阈值`设为目标单源上限，例如 −3 dB。上限越低，拦下的峰值越多，也为其他源留下更多空间。

3. `释放`决定峰值过后的恢复时间，可从 60 ms 开始。延长恢复能平滑增益变化，也可能压低后面的字。

![单源峰值限幅与两路同相信号的叠加](./assets/diagram.svg)

4. 两路相同且同相的 −6 dB 峰值相加可接近 0 dB。混音器中的正增益也会消耗滤镜留下的余量。

5. 在`设置 > 音频`将`峰值计类型`设为`真峰值 (更高的 CPU 使用率)`可估计采样间峰值。这只改变读数，无法修复采集端削波。
