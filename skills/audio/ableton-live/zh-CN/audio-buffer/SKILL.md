---
name: ableton-live-audio-buffer
title: "音频缓冲区、采样率与 CPU 负载"
description: "计算单个缓冲区的处理时限，区分缓冲时长与往返监听延迟。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["音频设置", "缓冲区", "采样率", "CPU"]
sources:
  - title: "Ableton · Live 12 · 第一步"
    url: "https://www.ableton.com/zh-cn/live-manual/12/first-steps/"
  - title: "Ableton · Live 12 · 计算机音频资源与策略"
    url: "https://www.ableton.com/zh-cn/live-manual/12/computer-audio-resources-and-strategies/"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# 音频缓冲区、采样率与 CPU 负载

Live 的 CPU 负载表比较处理一个音频缓冲区所需的时间与播放该缓冲区的时长。

1. 按 **⌘,**（**Ctrl+,**）打开设置中的 `Audio`，先选择音频接口，再调整采样率和缓冲区大小。部分 Windows ASIO 驱动在自己的控制面板中设置缓冲区。

2. 单个缓冲区时长（毫秒）为 **1,000 × 采样点数 ÷ 采样率**。在 **48 kHz** 下，128 个采样点约为 **2.67 毫秒**。

3. 软件监听时可减小缓冲区。若计算超时出现爆音，则增大缓冲区。往返延迟还取决于输入、输出、转换器和装置。

![48 kHz 时单个缓冲区的时长](./assets/diagram.svg)

4. 缓冲区采样点数固定时，采样率加倍会使单次处理时限减半，每秒处理的采样点数加倍。

5. 负载 **100%** 表示刚好用完处理时限。冻结轨道前，用混音器中各轨的性能影响指示条定位高负载装置链。
