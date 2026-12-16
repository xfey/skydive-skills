---
name: premiere-pro-dialogue-repair
title: "基本声音修复：降噪、去除嗡嗡声、消除齿音与减少混响"
description: "根据噪声频谱、频率和衰减时间选择对话修复控件。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["基本声音", "对话", "去除嗡嗡声", "消除齿音", "降噪"]
sources:
  - title: "在 Premiere 中修复对话 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/repair-dialogue.html"
  - title: "在 Premiere 中自动匹配音频响度 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/auto-match-audio-loudness.html"
  - title: "在 Premiere 中使用“基本音频”面板编辑音频 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/audio-editing-with-essential-sound-panel.html"
  - title: "How to Mix Sound in Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2021/11/12/how-to-mix-sound-for-video-in-premiere-pro"
  - title: "How to Remove Audio Noise | Adobe Premiere Pro CC & Audition CC Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2018/3/17/how-to-remove-audio-noise-adobe-premiere-pro-cc-audition-cc-tutorial"
---

# 基本声音修复：降噪、去除嗡嗡声、消除齿音与减少混响

固定频率的嗡声、宽频噪声和反射声需要不同处理。**修复**中的各项可独立开关。

1. 选同一话筒、同一房间的录音，在**窗口 > 基本声音**标记为**对话**，点**响度 > 自动匹配**拉齐各条录音。

2. 在**修复**中用**去除嗡嗡声**处理电源噪声，按电网频率选 **50 Hz** 或 **60 Hz**。低频碰撞声或风噪用**减少隆隆声**。

![先听噪声类型再选修复项](./assets/repair.svg)

3. 持续嘶声从**降噪 2/10** 起步。循环听停顿并逐步增加，元音开始出现水声就往回收。

4. 房间反射重时把**减少混响**设在 **1–2/10**。仅给齿音突出的片段开**消除齿音**，在相近音量下逐项旁路对比。

5. 噪声随时间变化时，指定目标轨道，按 **Cmd+K**（Windows **Ctrl+K**）切出受影响区段，仅在该段提高修复强度。

![缩短对白后的混响尾音](./assets/room-tail.svg)
