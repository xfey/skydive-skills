---
name: audition-diagnostic-repair
title: "诊断咔嗒声与削波峰值"
description: "扫描单个问题，区分脉冲移除与削波波形重建。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["诊断", "咔嗒声移除", "DeClipper", "自动咔嗒声移除"]
sources:
  - title: "Adobe Audition 中的诊断效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/diagnostics-effects-waveform-editor-only.html"
  - title: "应用降噪技术和恢复效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
---

# 诊断咔嗒声与削波峰值

咔嗒声是短脉冲。削波则是一系列采样被截在同一上限，形成平顶。

1. 在波形中打开`窗口 > 诊断`。从**效果**选**咔嗒声移除**。在**设置**降低**阈值**可检出更多事件，提高**复杂度**会加大处理量。

2. 点**扫描**，选中结果行，用放大镜查看瞬态。点**修复**只处理所选行，也可右键**创建标记**留待编辑。

![咔嗒声移除 · 孤立脉冲 · DeClipper · 平顶采样 · 插值法 · 估算峰值](./assets/diagram.svg)

3. 要实时重复处理，在效果组插入`降噪/恢复 > 自动咔嗒声移除`。要逐个排除正常起音则使用诊断。

4. 平顶波形在校正 DC 偏移前先选 **DeClipper**（爆音降噪器）。**容差** 1% 包含距最高振幅 1% 以内的峰值。增大**最小剪切大小**可跳过较短的连续采样。

5. 用**增益**留出余量。**插值法**中立方插值较快，严重削波可选 **FFT**。重新扫描并修复检出的区段。
