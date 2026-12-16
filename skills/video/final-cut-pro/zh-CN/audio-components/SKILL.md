---
name: final-cut-pro-audio-components
title: "立体声、双单声道与音频组件"
description: "将独立麦克风拆成组件并分别修剪，无需分离音频。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["音频配置", "双单声道", "音频组件"]
sources:
  - title: "Apple · 配置音频通道"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc1fab5f6/mac"
  - title: "Apple · 多通道音频编辑示例"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verdcd16ec/mac"
  - title: "Apple · 监听单声道或双单声道音频"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb5fd2aecd/mac"
---

# 立体声、双单声道与音频组件

立体声关联左右通道，双单声道提供两个可单独选择与混合的组件。

1. 剪辑前选择浏览器源片段，若只改一处则选时间线实例。打开“音频检查器 > 音频配置 > 通道”。

2. 两支独立麦克风选“双单声道”，真实立体声场保留“立体声”。先配置通道，后精修组件，重新配置可能重置已有编辑。

![两路录制通道，立体声 · 联动、双单声道 · 独立](./assets/diagram.svg)

3. 逐一浏览波形，取消勾选空通道或噪声输入。在各组件的“角色”菜单分配不同子角色。

4. 按 **⌃⌥S** 在时间线展开音频组件。单独修剪组件边缘或改变电平。再次按下同一快捷键折叠。
