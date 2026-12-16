---
name: logic-pro-varispeed
title: "变速模式与结果速度"
description: "按比例改变项目速度，选择补偿音高、磁带式变调或同步移调外部 MIDI。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["变速", "仅速度", "失谐"]
sources:
  - title: "Apple · Logic Pro · 使用变速修改音频的速度和音高"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp1cc678a7/mac"
  - title: "Apple · Logic Pro · 自定义控制条"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp5bdd6d9d/mac"
---

# 变速模式与结果速度

变速按比例缩放整个速度图。LCD 原速度栏仍显示缩放前的速度。

1. 按住 Control 点按控制条，选“自定义控制条和显示”，将 LCD 设为“自定”，勾选“变速”并点按其按钮。

2. 点按显示区上部，选“仅速度”。Logic 在主输出补偿速度带来的音高变化。

3. “变速（速度与音高）”联动速度和调音。速度加倍升高八度，减半降低八度。

![120 BPM 下的速度与音高](./assets/diagram.svg)

4. “变速与 MIDI”还将外部 MIDI 轨道移至最接近的半音，仍可能存在不足半音的偏差。

5. 点按下方单位选择 %、bpm、st 或 Hz。上下拖移或连按输入数值。范围为 −50% 至 +100%，120 BPM 降低 25% 后为 90 BPM。
