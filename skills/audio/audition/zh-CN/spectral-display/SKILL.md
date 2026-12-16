---
name: audition-spectral-display
title: "频谱频率显示的分辨率与刻度"
description: "权衡时间细节和频率分离度，调节可见动态范围。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["频谱频率显示", "FFT", "分贝范围"]
sources:
  - title: "使用 Adobe Audition 在波形编辑器中显示音频 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/displaying-audio-waveform-editor.html"
  - title: "使用 Audition 分析相位、频率和振幅 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/analyzing-phase-frequency-amplitude.html"
  - title: "了解默认键盘快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
  - title: "使用可视键盘快捷键和自定义快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/workspace-and-setup/finding-customizing-shortcuts.html"
---

# 频谱频率显示的分辨率与刻度

横向是时间，纵向由下到上是频率。黄色越亮，该时刻对应频率的能量越强。

1. 波形中按 **⇧D**（Shift+D）切换**频谱频率显示**。拖动分隔线分配两个视图的高度，双击控制柄隐藏或展开频谱。

2. 打开 `Adobe Audition > 设置 > 频谱显示`（Windows `编辑 > 首选项 > 频谱显示`）。**窗口化功能**影响能量向相邻频带扩散的程度。

![短窗 · 定位瞬态 · 长窗 · 分辨邻近频率 · 对数刻度 · 展开低频区域](./assets/diagram.svg)

3. 用 **⌘⇧↑/↓**（Ctrl+Shift+上/下箭头）调**频谱分辨率**。提高可分开相邻音调，降低可定位短促咔嗒声。

4. 增大**分贝范围**以显示微弱成分。此操作只改变显示对比度。

5. 用 **⌥⌘↑/↓**（Ctrl+Alt+上/下箭头）让标尺更偏对数或线性。按 Hz 等距显示便于数出整数倍谐波。
