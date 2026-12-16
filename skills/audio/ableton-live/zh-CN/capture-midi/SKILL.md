---
name: ableton-live-capture-midi
title: "捕捉 MIDI 与叠录模式"
description: "找回监听中的演奏，推算初始速度，向播放中的 Clip 叠加音符。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["捕捉 MIDI", "叠录", "Session 录音"]
sources:
  - title: "Ableton · Live 12 · 录制新 Clip"
    url: "https://www.ableton.com/zh-cn/live-manual/12/recording-new-clips/#capturing-midi"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
  - title: "Ableton · Live 12.4 版本说明"
    url: "https://www.ableton.com/en/release-notes/live-12/#live-124"
---

# 捕捉 MIDI 与叠录模式

捕捉功能使用已开启【预备录制】或监听设为 `In` 的 MIDI 轨道近期输入。焦点决定新 Clip 出现在哪个界面。

1. 聚焦 Session 或 Arrangement 界面，演奏后单击控制栏的【捕捉 MIDI】。各监听轨道都可生成 Clip。

2. **12.0–12.3** 可按 **⇧⌘C**（**Ctrl+Shift+C**）捕捉 MIDI。**12.4** 已取消这个快捷键，改用于在 Arrangement 复制时间。请使用控制栏按钮。

3. 在停播的空 Set 中，演奏到下一小节强拍处停下。Live 在 **80–160 BPM** 内估速，划定 Loop 并开始播放。

![捕捉到的音符去向](./assets/diagram.svg)

4. 已有素材或正在播放时，捕捉沿用当前速度。在同轨 Clip 播放时跟奏再捕捉，可直接叠加音符。

5. 需要连续叠录时，开启轨道【预备录制】，在 Session Clip 播放时切换【Session 录音】。在 Arrangement 录音时启用【MIDI Arrangement叠录】以保留原音符。
