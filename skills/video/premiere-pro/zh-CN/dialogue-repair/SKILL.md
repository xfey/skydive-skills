---
name: premiere-pro-dialogue-repair
title: "用基本声音修复采访底噪并保留辅音"
description: "匹配对白响度，区分电流嗡声和宽频底噪，按录音环境收短混响尾音。"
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

# 用基本声音修复采访底噪并保留辅音

选一句含短暂停顿、长元音和齿音的对白，分别听底噪、音色和辅音。

1. 选同一话筒、同一房间的录音，在**窗口 > 基本声音**标记为**对话**，点**响度 > 自动匹配**拉齐各条录音。
2. 展开**修复**，电源嗡声试**去除嗡嗡声**，中国电网选 50 Hz，其他地区按电源频率选 60 Hz。低频碰麦声可试**减少隆隆声**。

![先听噪声类型再选修复项](./assets/repair.svg)

3. 持续嘶声从**降噪 2/10** 起步。循环听停顿并逐步增加，元音开始出现水声就往回收。
4. 房间反射重时把**减少混响**设在 **1–2/10**。仅给齿音突出的片段开**消除齿音**，在相近音量下逐项旁路对比。
5. 个别句子底噪过大时，在换气处按 **Cmd+K**（Windows **Ctrl+K**）分开，单独调这一段。交付响度要量最终混音。

![缩短对白后的混响尾音](./assets/room-tail.svg)
