---
name: final-cut-pro-synchronized-clips
title: "同步片段与分机录音"
description: "对齐独立录音，停用机内参考声。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["同步片段", "波形", "时间码"]
sources:
  - title: "Apple · 同步音频和视频"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc1fabc30/mac"
  - title: "Apple · 配置音频通道"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc1fab5f6/mac"
  - title: "Apple · 音频通道和组件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verdcd140a/mac"
---

# 同步片段与分机录音

同步片段把相关音视频组合为一个浏览器项目，同时保留原始素材。

1. 在浏览器选择摄像机与录音机素材。选取“片段 > 同步片段”（**⌥⌘G**），设定名称和目标事件。

2. 两者录有共同声音时勾选“将音频用于同步”。若录制时已锁定同一时间码，在自定义设置中选用“时间码”。

![按瞬态对齐，机内录音、外录音频、同步点](./assets/diagram.svg)

3. 若波形容易混淆，先在各源片段共同的瞬态处按 **M**。选择“片段上的第一个标记”，再用波形匹配细化偏移。

4. 勾选“停用 AV 片段上的音频组件”，让参考麦克风退出混音，保留外录音频。

5. 选取“片段 > 打开片段”调整内部偏移。固定误差可整体平移，误差逐渐增大则需检查时钟或速率。
