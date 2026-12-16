---
name: logic-pro-flashback-capture
title: "MIDI 与音频的闪回采集缓存"
description: "用 Shift-R 找回最近的演奏，区分停止时的 MIDI 采集与播放期间的音频采集。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11.2–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["闪回采集", "采集录音", "MIDI"]
sources:
  - title: "Apple · Logic Pro · 采集最近的 MIDI 演奏"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpdc0bf889/mac"
  - title: "Apple · Logic Pro · 采集最近的音频演奏"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpa5d2f9b8/mac"
---

# MIDI 与音频的闪回采集缓存

在提供闪回采集的版本中，即使没按过录音，**⇧R** 也能将缓存输入放进片段。

1. 聚焦软件乐器轨道并演奏 MIDI。按 **⇧R** 或按住 Control 点按录音并选“闪回采集”。早期仅支持 MIDI 的版本使用“采集录音”。

2. 播放时 Logic 收集音符和控制器信息。开启循环后，每轮含事件的演奏都可生成独立分段。

3. 停止时采集 MIDI，暂停 20 秒会丢弃此前事件。较短但达到 1.5 小节的空隙可能隐藏前面的音符，向左拉开片段即可显示。

![不同走带状态下的输入采集](./assets/diagram.svg)

4. 采集音频时，聚焦输入正确的音频轨道并开始播放。需要有声音输入，项目播放至少 4 秒。缓存最多保留 1 分钟。

5. 停止后选择目标音频轨道，按 **⇧R**。片段出现在检测到输入的时刻。此时切换轨道不会改变已经采集的输入声道对。
