---
name: obs-studio-twitch-vod-track
title: "Twitch 直播与 VOD 音轨"
description: "分开配置直播与回放混音，独立选择本地录制音轨。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["Twitch VOD 音轨", "直播", "音轨"]
sources:
  - title: "Twitch VOD Track Guide"
    url: "https://obsproject.com/zh-cn/kb/twitch-vod-track-guide"
  - title: "Multiple Audio Track Recording Guide"
    url: "https://obsproject.com/zh-cn/kb/multiple-audio-track-recording-guide"
---

# Twitch 直播与 VOD 音轨

Twitch 可接收第二套完整混音供回放使用。要进入回放的每个声音都要分配到这套混音。

1. 在`设置 > 直播`选择 Twitch。在`设置 > 输出`将`输出模式`设为`高级`，打开`直播`。回放选项是否显示取决于平台与输出配置。

2. 将`音轨`设为 **1**，勾选`Twitch VOD 音轨`并选 **2**。直播和回放需使用不同编号。

3. 打开`编辑 > 高级音频设置`修改`音轨`。讲话和共用应用声音勾 **1、2**，直播专用源只勾 **1**。

![讲话进入三条音轨，直播专用输入只进第 1 轨](./assets/diagram.svg)

4. 若桌面混音包含直播专用源，它仍可能进入第 2 轨。按应用分开采集才能独立控制回放。

5. 本地`录制`单独选择写入音轨。若需独立麦克风音轨，再给麦克风行勾 **3**，同时在录制页启用第 3 轨。
