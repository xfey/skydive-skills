---
name: audacity-overdub-latency
title: "配音监听与延迟补偿"
description: "测量参考节拍与回录信号的偏移量，校正新录音的位置。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["延迟补偿", "声音输入监控", "缓冲大小"]
sources:
  - title: "Audacity Manual · Audio Settings Preferences"
    url: "https://manual.audacityteam.org/man/audio_settings_preferences.html"
  - title: "Audacity Manual · Transport Menu: Transport Options"
    url: "https://manual.audacityteam.org/man/transport_menu_transport_options.html"
  - title: "Audacity Support · Latency Compensation"
    url: "https://support.audacityteam.org/troubleshooting/solving-recording-problems/latency-compensation"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 配音监听与延迟补偿

延迟补偿移动录音在时间轴上的位置。耳机回听滞后则需调整监听路径。

1. 在 `播录 > 播录选项` 开启 `录音时聆听其他音轨`。用声卡直接监听时关闭 `启用声音输入监控`。

2. 打开 `音频设置 > 音频设置`，将 `延迟补偿` 设为 0 ms。测量时保持 `缓冲大小` 不变。

3. 用 `生成 > 节奏轨道` 生成节拍。将麦克风靠近扬声器，回到起点，按默认键 **⇧R**（**Shift+R**）录到新轨。

![参考节拍 0 ms，回录节拍 +84 ms，补偿后 −84 ms](./assets/diagram.svg)

4. 放大并从原声起音处拖到回录的对应起音处，读取选区长度。回录晚 0.084 秒时填 **−84 ms**。

5. 再次回录，从当前补偿值减去剩余延迟。换设备或改变缓冲大小后重新测量。
