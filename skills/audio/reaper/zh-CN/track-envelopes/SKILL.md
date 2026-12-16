---
name: reaper-track-envelopes
title: "效果前后的轨道包络"
description: "分开控制进入处理器的增益和送入混音的音量。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["效果前音量", "音量微调", "包络点"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 362"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=362"
  - title: "REAPER Videos · The Automation Basics"
    url: "https://www.reaper.fm/videos.php#IBPIjLLnDhk"
---

# 效果前后的轨道包络

1. 点轨道自动化按钮，通常显示 `Trim`。在 `Track Envelopes` 启用并显示所需包络。**V** 切换所选轨的音量包络。

2. `Volume (Pre-FX)` 在插入效果链之前改变电平。这里削低峰值会改变压缩器或饱和器的驱动量。

3. `Volume` 位于轨道效果之后。用它调整处理后的声音，压缩器输入保持原样。推子前发送仍然独立。

![音量的作用位置](./assets/diagram.svg)

4. `Trim Volume` 在已有音量变化上叠加增益曲线。水平的 −2 dB 微调线会让全段降低 2 dB。

5. **⇧ 点按**（**Shift 点按**）包络线插点。拖动两点间的线段可一起升降两点，**⌘ 拖动**（**Ctrl 拖动**）可自由绘制。

6. 右键点节点设置形状与数值。用 `Options > Envelope points > Move envelope points with media items` 决定移动媒体时自动化是否跟随。
