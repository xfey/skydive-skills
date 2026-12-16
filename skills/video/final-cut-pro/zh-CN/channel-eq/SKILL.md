---
name: final-cut-pro-channel-eq
title: "Channel EQ 频段、Q 值与分析器"
description: "用频谱区分低频轰鸣、共振峰与整体音色。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["Channel EQ", "高通滤波器", "分析器"]
sources:
  - title: "Apple · 调整音频效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb71ca9ce/mac"
  - title: "Apple · Channel EQ 控制"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro-logic-effects/lgex92fd757d/mac"
  - title: "Apple · 增强音频"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc1fab873/mac"
---

# Channel EQ 频段、Q 值与分析器

频率决定钟形曲线中心，增益决定衰减或提升，Q 越高频带越窄。

1. 选择音频组件，按 **⌘5** 搜索并应用“Channel EQ”。点按音频检查器中效果旁的“控制”。

2. 启用分析器并播放。用最左端的低切频段消除轰鸣。对白可从 70 Hz、每倍频程 12 dB 起调，保留人声厚度。

![相同衰减量，不同 Q 值，宽频带 · Q 1、窄频带 · Q 4](./assets/diagram.svg)

3. 水平拖动钟形频段到共振处，向下拉以衰减。窄带衰减可从 Q 约 4 开始，宽范围塑形可用约 1。

4. 用高频搁架渐变调整高频。旁通对比时匹配输出增益，避免把音量增加当作清晰度提升。
