---
name: audition-phase-analysis
title: "相位表与自动相位校正"
description: "区分极性反转和声道时间差，校正立体声录音。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["相位表", "自动相位校正", "极性"]
sources:
  - title: "使用 Audition 分析相位、频率和振幅 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/analyzing-phase-frequency-amplitude.html"
  - title: "应用降噪技术和恢复效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
---

# 相位表与自动相位校正

极性反转让波形上下翻转，延迟则使其水平移动，各频率的相移不同。

1. 打开`窗口 > 相位表`播放立体声。+1 表示声道高度一致，接近零表示相关性弱，−1 表示同一内容极性相反。

2. 在波形中对照两个声道的同一起音。若副本极性相反，先用标尺旁的声道按钮只选一个声道，再用`效果 > 反转`。

![极性相反 · 相关性 −1 · 时间偏移 · 声道延迟 · 对齐的副本 · 相关性 +1](./assets/diagram.svg)

3. 若起音错位，打开`效果 > 降噪/恢复 > 自动相位校正`。固定延迟可开启**全局时间变换**并调整声道偏移。

4. 偏移随时间变化时选**自动对齐声道**。减小**时间分辨率**可缩短处理区间，放慢**响应性**可提高精度。

5. 只有需要同时把声像移向中央时才开启**自动中置声场**。合并为单声道试听共有成分有无抵消。
