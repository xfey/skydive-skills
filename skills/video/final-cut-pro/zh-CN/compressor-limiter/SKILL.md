---
name: final-cut-pro-compressor-limiter
title: "Compressor 增益减少与 Limiter 上限"
description: "先控制持续的动态变化，再限制短暂峰值。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["压缩器", "限制器", "真实峰值"]
sources:
  - title: "Apple · 调整音频效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb71ca9ce/mac"
  - title: "Apple · Compressor 控制"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro-logic-effects/lgex931a1d54/mac"
  - title: "Apple · Limiter"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro-logic-effects/lgex931a007e/mac"
---

# Compressor 增益减少与 Limiter 上限

Compressor 按比率压缩超出临界值的变化，Limiter 约束最终峰值。

1. 按 **⌘5** 依次给同一组件应用“Compressor”和“Limiter”。在音频检查器分别打开效果的“控制”。

2. 在 Compressor 关闭“自动增益”。可试 **3:1**，降低“临界值”使较强语句减少 3–6 dB。稳态时超出 9 dB 会压至超出 3 dB。

![静态电平响应，临界值、比率 3:1、峰值上限](./assets/diagram.svg)

3. 起音可从 10 ms、释音从 100 ms 开始。较快起音可控制瞬态。字间音量起伏明显时延长释音。用“补偿”匹配旁通音量。

4. 在 Limiter 选择“精度”并启用“真实峰值检测”。将“输出电平”设为交付上限。“提前”允许在峰值到达前开始限制。
