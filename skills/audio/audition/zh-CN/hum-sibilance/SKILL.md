---
name: audition-hum-sibilance
title: "消除嗡嗡声的谐波与消除齿音的检测频段"
description: "用固定陷波去除整组谐波，或在齿音超过阈值时压缩指定频带。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["消除嗡嗡声", "消除齿音", "谐波"]
sources:
  - title: "应用降噪技术和恢复效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
  - title: "向音频应用振幅和压缩效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/amplitude-compression-effects.html"
---

# 消除嗡嗡声的谐波与消除齿音的检测频段

嗡声产生等距谱峰，齿音则表现为间歇性的高频能量。

1. 打开`效果 > 降噪/恢复 > 消除嗡嗡声`。将**频率**设为测得的基频，常为 50 或 60 Hz。用**仅输出嗡嗡声**监听被移除的内容。

2. 提高 **Q** 可收窄陷波。根据实际谱峰调整**增益**、**谐波数**及**谐波斜率**，然后关闭单独监听。

![嗡声 · 50 · 100 · 150 Hz · 消除嗡嗡声 · 高 Q · 窄陷波 · 消除齿音 · 检测频段](./assets/diagram.svg)

3. 辅音产生短促嘶声时，选`效果 > 振幅与压缩 > 消除齿音`。开启**仅输出齿音**，扫动**中心频率**。

4. 收窄**频段宽度**直到监听中不再有元音。关闭单独监听，降低**阈值**，观察**增益降低**是否随辅音出现。

5. **多频段**只衰减齿音频段。**宽带**在该频段触发压缩时降低整个信号。
