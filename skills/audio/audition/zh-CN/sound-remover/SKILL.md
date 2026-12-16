---
name: audition-sound-remover
title: "声音移除的模型与改进遍数"
description: "学习特定声音的变化规律，抑制较长选区中的同类声音。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["声音移除", "了解声音模型", "FFT"]
sources:
  - title: "应用降噪技术和恢复效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
  - title: "使用波形编辑器并应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-waveform-editor.html"
---

# 声音移除的模型与改进遍数

声音移除可以学习随时间变化的模式。稳定背景通常更适合用噪声样本描述。

1. 在波形中单独选出干扰声，打开`效果 > 降噪/恢复 > 声音移除（处理）`。点**了解声音模型**。

2. 重新圈选包含多次干扰声的完整区间。同一声音出现在其他文件时，可保存模型复用。

![了解声音模型 · 单独的声音模式 · 目标选区 · 多处匹配 · 改进 · 保留的频带](./assets/diagram.svg)

3. **声音模型复杂性**（1–100）描述干扰声，**内容复杂性**（5–100）描述要搜索的混合信号。

4. 增加**声音改进遍数**细化模型，增加**内容改进遍数**在混合信号中重复查找。两者都会增加处理时间。

5. 语音与干扰重叠时启用**针对语音的增强**。试听时若有效谐波仍保留，可增加**增强抑制**强度，最后点**应用**。
