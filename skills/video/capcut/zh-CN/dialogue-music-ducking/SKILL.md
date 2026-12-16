---
name: capcut-dialogue-music-ducking
title: "人声分离、响度统一与配乐压低"
description: "先分离人声、统一多段口播响度，再用四个音量关键帧给每句话让出空间。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [人声分离, 响度统一, 音量关键帧, 背景音乐, 口播混音]
sources:
  - title: "剪映专业版 · 电脑端功能介绍"
    url: "https://www.capcut.cn/"
  - title: "如何快速统一音量 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV18P411h7bj/"
  - title: "CapCut Audio Ducking Tutorial · Metics Media+"
    url: "https://www.youtube.com/watch?v=UwkwhHNJaa8"
  - title: "Loudness Normalization: Fix Uneven Volume"
    url: "https://www.capcut.com/tools/loudness-normalization"
---

# 人声分离、响度统一与配乐压低

**响度统一** 缩小多段口播之间的响度差。配乐轨用四个 **音量** 关键帧分别控制压低、保持和恢复。

1. 对白和配乐分轨。混合录音打开 `音频 > 基础 > 人声分离`，选 **保留人声** 提取对白，选 **去除人声** 保留伴奏。开关分离对比字头是否完整。
2. 先对各段口播启用 **响度统一**，连听两段录音的接缝。仍有明显落差时用 **音量** 微调，再配音乐。

![只处理口播轨，在独立配乐轨上做音量变化](./assets/tracks.svg)

3. 选独立配乐片段，点 `基础 > 音量` 旁的菱形。开口前 **0.2 秒** 设 **−6 dB**，第一个字落在 **−18 dB**。这组示例是片段音量，共压低 **12 dB**。
4. 尾字结束时再打一个 **−18 dB** 的点，过 **0.4 秒** 恢复到 **−6 dB**。两句话之间的停顿短于两段斜坡的总时长时，保持低音量接下一句。

![四个关键帧控制音乐提前压低和延后恢复](./assets/envelope.svg)
