---
name: audacity-system-audio
title: "系统音频与回环录音路由"
description: "通过 WASAPI、Core Audio 虚拟设备或 Linux 监听源把桌面输出送回 Audacity。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["Core Audio", "Windows WASAPI", "PipeWire", "PulseAudio"]
sources:
  - title: "Audacity Manual · Tutorial - Recording Computer Playback on Mac"
    url: "https://manual.audacityteam.org/man/tutorial_recording_computer_playback_on_mac.html"
  - title: "Audacity Manual · Tutorial - Recording Computer Playback on Windows"
    url: "https://manual.audacityteam.org/man/tutorial_recording_computer_playback_on_windows.html"
  - title: "Audacity Manual · Tutorial - Recording Computer Playback on Linux"
    url: "https://manual.audacityteam.org/man/tutorial_recording_computer_playback_on_linux.html"
  - title: "Audacity Support · Recording desktop audio"
    url: "https://support.audacityteam.org/basics/recording-desktop-audio"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 系统音频与回环录音路由

录制源要对应应用实际使用的播放端点。选麦克风会录入环境声。

1. 关闭 `播录 > 播录选项 > 启用声音输入监控` 以切断反馈回路。在 `音频设置 > 音频主机` 选择音频后端。

2. **macOS** 下用 Core Audio，把系统输出送到 BlackHole 等虚拟设备。要同步监听，将虚拟设备和扬声器编入多输出设备。

3. 在 `音频设置 > 录音设备` 直接选择该虚拟设备，将其采样率与输出设备对齐。

![Core Audio 虚拟设备输入，Windows WASAPI 端点回环，PulseAudio / PipeWire 输出监听源](./assets/diagram.svg)

4. **Windows** 下选 Windows WASAPI 及实际播放端对应的 (loopback) 输入。先开始播放，空闲端点可能使录制停滞。

5. **Linux** 下通过 PulseAudio 或 PipeWire 的 PulseAudio 兼容服务从 pulse/default 录制。在 pavucontrol 中将正在录制的 Audacity 流接到输出设备的监听源。
