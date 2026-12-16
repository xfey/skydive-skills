---
name: audition-noise-print
title: "捕捉噪声样本与降噪（处理）"
description: "采集稳定底噪，监听被减去的信号，权衡频率细节与瞬态拖尾。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["捕捉噪声样本", "降噪", "FFT"]
sources:
  - title: "应用降噪技术和恢复效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
  - title: "了解默认键盘快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 捕捉噪声样本与降噪（处理）

噪声样本估算各频带底噪。样本混入有效声音时，该成分也可能被削弱。

1. 在波形中选至少半秒纯噪声。按 **⇧P**（Shift+P）或选`效果 > 降噪/修复 > 捕捉噪声样本`。

2. 重新选择待处理段落，或按 **⌘A**（Ctrl+A）全选。在同一子菜单打开**降噪（处理）**。复用 `.fft` 样本时采样类型须匹配。

![捕捉噪声样本 · 纯噪声 ≥ 0.5 秒 · 仅输出噪声 · 监听差值 · 应用 · 关闭噪声监听](./assets/diagram.svg)

3. **降噪**控制百分比，**降噪幅度**控制衰减分贝数。从约 6 dB 开始边试听边增加。用蓝色控制曲线指定重点处理的频带。

4. 在**高级**中为稳定音调试用 4096–8192 的 **FFT 大小**，瞬态可减小。**频谱衰减率**可从 40%–75% 试起，过低易有水泡声，过高会残留噪声。

5. 开启**仅输出噪声**。若听到语音或起音，降低衰减量。关闭此项试听保留的信号，再点**应用**。
