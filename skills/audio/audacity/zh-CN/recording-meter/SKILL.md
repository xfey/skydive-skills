---
name: audacity-recording-meter
title: "录音电平表、峰值余量与丢失标记"
description: "录制前监看输入，区分过载采样与录音数据丢失。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["录制指示", "启用静默监听", "侦测丢失"]
sources:
  - title: "Audacity Manual · Meter Toolbars"
    url: "https://manual.audacityteam.org/man/meter_toolbar.html"
  - title: "Audacity Manual · Audio Setup Toolbar"
    url: "https://manual.audacityteam.org/man/audio_setup_toolbar.html"
  - title: "Audacity Manual · Recording Preferences"
    url: "https://manual.audacityteam.org/man/recording_preferences.html"
  - title: "Audacity Manual · Audio Settings Preferences"
    url: "https://manual.audacityteam.org/man/audio_settings_preferences.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 录音电平表、峰值余量与丢失标记

输入过载会削平峰顶。即使电平远低于零，录制时也可能丢失一段数据。

1. 在 `音频设置` 中设置 `录音设备` 与 `录音通道`。单路输入用单声道，左右成对输入用双声道。

2. 右击麦克风电平表选 `启用静默监听`。即可观察输入峰值，无需录制或将输入送到扬声器。

3. 送入预计最响的信号。用输入滑块或声卡增益让峰值接近 −6 dBFS。扬声器滑块只改变监听音量。

![输入峰值 −6 dBFS，过载 峰顶削平，丢失 缺失时段](./assets/diagram.svg)

4. 红色过载标志提示输入过强。若信号送入 Audacity 前已经削顶，应降低硬件增益。

5. 在 `首选项 > 录音`（**⌘,** 或 **Ctrl+P**）开启 `侦测丢失`。停止后查看 `丢失` 标签。频繁丢失时增大 `音频设置 > 音频设置 > 缓冲大小`。
