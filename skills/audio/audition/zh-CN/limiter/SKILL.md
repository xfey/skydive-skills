---
name: audition-limiter
title: "强制限幅的时间参数与真峰值上限"
description: "调节输入、峰值上限和恢复时间，控制采样间峰值。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["强制限幅", "预测时间", "真峰值"]
sources:
  - title: "向音频应用振幅和压缩效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/amplitude-compression-effects.html"
  - title: "调整响度以在文件之间进行匹配 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/match-loudness.html"
  - title: "如何在 Audition 中使用特殊效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/special-effects.html"
---

# 强制限幅的时间参数与真峰值上限

采样峰值取自离散采样值。重建采样点之间的波形后，真峰值可能更高。

1. 在改变增益的效果之后插入`效果 > 振幅与压缩 > 强制限幅`。**最大振幅**设上限，**输入增强**先设 0 dB。

2. 提高**输入增强**会让更多峰值触发限幅。−3 dBFS 的峰值提升 4 dB 后，若上限为 −1 dBFS，约需衰减 2 dB。

![输入增强 · 抬高信号 · 最大振幅 · 限制峰值 · 真峰值 · 采样点之间](./assets/diagram.svg)

3. **预测时间**至少设 5 毫秒以提前响应峰值。**释放时间**可从 100 毫秒开始。释放过长会持续压低峰值后的声音。

4. 启用**链接声道**，让各声道同步衰减，维持立体声位置。用相近的监听电平比较旁路效果。

5. 交付要求使用 dBTP 时，选可用的**真峰值**模式，或在`窗口 > 匹配响度`设**最高实际峰值级别**。有损编码后重新测量。
