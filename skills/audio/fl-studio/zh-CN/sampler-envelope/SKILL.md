---
name: fl-studio-sampler-envelope
title: "音量包络与切断组"
description: "塑造音符释放段，限制低音重叠，并设置踩镲的单向切断关系。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["音量包络", "自切断", "切断组", "808"]
sources:
  - title: "Image-Line · Sampler envelopes and LFOs"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_ins.htm"
  - title: "Image-Line · Miscellaneous channel settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_misc.htm"
---

# 音量包络与切断组

1. 在通道机架（**F6**）点击采样器，打开【包络 / 乐器设置 > 音量】。启用包络后，音符长度参与控制播放。

2. ATT 控制起音，HOLD 保持峰值，DEC 衰减至 SUS 延音电平。松键触发 REL。要紧贴音长，可从零起音、满延音和短释放开始。

3. 右键点击通道按钮 >【自切断】。扳手页的【切断组】会自动填入相同的切断和被切断编号，使新步进中断前一步。

![音量 → 保持 → 释放 · 自切断 → 重新触发 · 切断 1 → 被切断 1 → 单向截断](./assets/diagram.svg)

4. 对钢琴卷帘中重叠的 808 音符，将【扳手 > 复音 > 最大值】设为 1，或缩短音尾。步进的自切断对卷帘音符作用不同。

5. 将闭镲的【切断】设为 1，开镲的【被切断】设为 1，反向栏留空即可单向切断。其他组合另选空闲编号。

6. 切断发送松键信号。即使编号正确，过长的包络释放仍会留下尾音，可缩短接收乐器的 REL。
