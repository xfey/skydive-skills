---
name: powerpoint-media-captions
title: "隐藏式字幕轨道与播放语言"
description: "为嵌入视频附加可切换的定时字幕，区分媒体字幕与实时语音字幕。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [隐藏式字幕, WebVTT, 插入字幕, 播放]
sources:
  - title: "在 PowerPoint 中向媒体添加隐藏式字幕或字幕 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/add-closed-captions-or-subtitles-to-media-in-powerpoint"
  - title: "Present with real-time, automatic captions or subtitles in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/present-with-real-time-automatic-captions-or-subtitles-in-powerpoint"
  - title: "压缩媒体文件 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/compress-your-media-files"
---

# 隐藏式字幕轨道与播放语言

选中本地嵌入的视频，打开`播放 > 插入字幕 > 插入字幕`。新版 Mac 和 Windows Microsoft 365 可选择 WebVTT（`.vtt`）文件。

1. UTF-8 文件首行为 `WEBVTT`，空一行后写时间范围，如 `00:00:02.000 --> 00:00:04.500`，下一行写字幕。各条字幕用空行分隔。

2. 扩展名前可加语言代码，如 `clip.en.vtt` 或 `clip.zh-CN.vtt`。每种语言分别**插入字幕**，播放时从 **CC** 菜单切换。

![插入字幕、播放、CC](./assets/media-captions.svg)

3. 若替换时仅有**删除所有字幕**，可先移除整组再重新插入所需文件。**压缩媒体**可能移除字幕流，应保留原文件。

4. `幻灯片放映 > 字幕设置`使用实时麦克风语音，可指定口语、字幕语言和位置。这些设置不会生成视频字幕文件。
