---
name: logic-pro-autopunch-recording
title: "在较长循环内自动插入录音"
description: "分开设置反复播放的范围与每轮实际录入的较短区间。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["自动插入", "循环", "定位符"]
sources:
  - title: "Apple · Logic Pro · 插入音频录音的入点和出点"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb19bfd0d/mac"
  - title: "Apple · Logic Pro · 录制多个音频分段"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb19806af/mac"
---

# 在较长循环内自动插入录音

循环提供补录前后的试听时间，红色插入定位符限定新片段的范围。

1. 点按音频轨道头的 **R** 启用录音。按 **C**，拖移黄色循环条覆盖完整播放范围。

2. 按 **⌃⌥⌘P** 打开自动插入，或按住 Control 点按控制条，在“自定义控制条和显示”中添加自动插入按钮。

3. 在标尺中间三分之一处拖出红色范围。分别拖动两端微调插入录音的入点和出点。

![两组独立定位符](./assets/diagram.svg)

4. 按 **R** 开始录音。播放先经过预留段，在红色两端进入和退出录音，到循环末尾回到左定位符。

5. 要保留各轮分段，在 `Logic Pro > 设置 > 录音 > 重叠轨道录音 > 音频循环打开` 中选“创建分段文件夹”。
