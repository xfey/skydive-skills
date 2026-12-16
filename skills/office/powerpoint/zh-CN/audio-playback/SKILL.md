---
name: powerpoint-audio-playback
title: "跨幻灯片播放音频、剪裁与淡化"
description: "设置音频开始方式、跨页范围以及实际播放的片段。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [播放, 在后台播放, 剪裁音频, 淡入, 循环播放]
sources:
  - title: "在 PowerPoint 演示文稿中添加或删除音频 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/training/add-or-delete-audio-in-your-powerpoint-presentation"
  - title: "在 PowerPoint 的幻灯片放映中跨多个幻灯片播放音乐 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/play-music-across-multiple-slides-in-your-slide-show-in-powerpoint"
  - title: "在 PowerPoint 中剪裁视频、音乐剪辑或声音剪辑 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/trim-a-video-music-clip-or-sound-clip-in-powerpoint"
---

# 跨幻灯片播放音频、剪裁与淡化

在起始页用`插入 > 音频`插入文件。选中扬声器图标，点`播放 > 在后台播放`，让音频自动开始并跨页播放。

1. 需要单独控制时，分别设置**开始**与**跨幻灯片播放**。**循环播放，直到停止**重复短音频。选**放映时隐藏**后宜用自动或单击序列启动。

2. 选**剪裁音频**。拖动绿色和红色手柄或输入开始、结束时间。可播放时长为终点减起点，剪裁改变文稿内的播放边界。

![剪裁音频、淡入、淡出](./assets/audio-playback.svg)

3. 按剪裁后的端点设置**淡入**与**淡出**秒数。两者之和小于片段时长时，中间会保留原音量区间。

4. Windows 在音频行打开`动画窗格 > 效果选项 > 停止播放 > 在…张幻灯片后`，张数包含起始页。Mac 若无此项，可按排练时长剪裁。
