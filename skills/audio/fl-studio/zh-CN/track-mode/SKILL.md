---
name: fl-studio-track-mode
title: "乐器轨道与音频轨道"
description: "将播放列表轨道头与乐器、混音器插入轨链接，或恢复自由编排。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["轨道模式", "乐器轨道", "音频轨道"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
---

# 乐器轨道与音频轨道

1. 在播放列表（**F5**）右键点击轨道头，打开【轨道模式】。未分配的行可混放样式、音频与自动控制剪辑，各声源保留自己的路由。

2. 选择【乐器轨道】并指定音源，或把音源预设拖到轨道头。FL Studio 会链接通道、播放列表轨道和混音器插入轨。

3. 选择【乐器轨道 > 使用现有】可关联已加载的通道。修改链接轨道的名称或颜色会同步到组内其他成员。

![未分配 → 可混放剪辑 · 乐器轨道 → 通道 → 插入轨 · 音频轨道 → 共用插入轨](./assets/diagram.svg)

4. 【音频轨道】要求指定混音器目标。拖入的音频剪辑沿用该插入轨，从关联输入录音时会在链接轨道上放置录音片段。

5. 将采样拖到轨道头选择用途。作为音频轨道时直接在时间线上播放，作为乐器轨道时载入采样器，由音符触发。

6. 切回【轨道模式 > 未分配】解除关联。若要改派已有素材，另行查看通道的混音器选择器。
