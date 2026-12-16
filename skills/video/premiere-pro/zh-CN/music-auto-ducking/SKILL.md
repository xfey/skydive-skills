---
name: premiere-pro-music-auto-ducking
title: "让配乐自动闪避对白并跨过短暂换气"
description: "用对白生成音乐音量关键帧，手调句间回升，避免背景音乐忽大忽小。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["基本声音", "自动闪避", "旁白", "音量关键帧"]
sources:
  - title: "在 Premiere 中自动闪避音频 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/automatically-duck-audio.html"
  - title: "在 Premiere 中使用“基本音频”面板编辑音频 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/audio-editing-with-essential-sound-panel.html"
  - title: "How to Mix Sound in Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2021/11/12/how-to-mix-sound-for-video-in-premiere-pro"
---

# 让配乐自动闪避对白并跨过短暂换气

片头保留配乐原音量，第一字前压低，最后一句说完再恢复。

1. 打开**窗口 > 基本声音**，旁白标记为**对话**，配乐标记为**音乐**。只选音乐，启用并展开**闪避**。
2. 在**闪避对象**中只点亮对话图标。先试**闪避量 −12 dB、淡化持续时间 600 毫秒**，快节奏剪辑可缩到 250 毫秒。

![开口前完成淡化](./assets/duck.svg)

3. 将**淡化位置**放到对白外侧，开口前就压低音乐。边听轻声字边调**敏感度**。若有**自动更新关键帧**，剪辑阶段可保持开启。
4. 手动精修时关掉自动更新，点**生成关键帧**。拉高音乐轨，查看每句前后的四个音量点。
5. 若换气 300 毫秒时音乐突然抬头，选中间隙内的高点并按 **Delete** 删除，保留两端等高的低点。重新生成会覆盖手调结果。

![跨过换气间隙保持低音量](./assets/breath.svg)
