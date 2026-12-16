---
name: audition-speech-leveler
title: "语音音量均衡与底噪控制"
description: "平衡轻重语句，同时限制均衡器对背景噪声的提升。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["语音音量均衡", "目标动态范围", "噪声门"]
sources:
  - title: "向音频应用振幅和压缩效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/amplitude-compression-effects.html"
  - title: "了解如何编辑音频和使用“基本声音”面板 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/essential-sound-panel.html"
---

# 语音音量均衡与底噪控制

语音音量均衡在剪辑内部动态调整增益。整体响度增益则让各句同幅变化。

1. 选`效果 > 振幅与压缩 > 语音音量均衡`。循环一段带停顿的轻声语音。先调低**目标音量电平**和**调平量**。

2. 逐步增加**调平量**，让字音高于背景。若句间停顿的底噪也起伏变大，回调此值。

![输入 · 语句强弱不一 · 调平量 · 提升较轻的语音 · 噪声门 · 控制低电平](./assets/diagram.svg)

3. 切到较响的区间，参照 0 dBFS 调**目标音量电平**。这里以振幅为基准，与综合响度 LUFS 分开设置。

4. **目标动态范围**可试 −45 至 −60 dB。数值越负，背景提升越少，轻声的调平作用也越弱。

5. 短促轻音节可启用**增强较低信号**。开启**噪声门**后若字尾消失，降低门限。
