---
name: yt-studio-caption-files
title: "带时间码的字幕上传与文件格式"
description: "保留 SRT 或 WebVTT 已有时间码，避免重新对齐原语音。"
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["字幕", "SRT", "VTT", "上传文件"]
sources:
  - title: "YouTube 帮助 · 添加字幕"
    url: "https://support.google.com/youtube/answer/2734796?hl=zh-Hans"
  - title: "YouTube 帮助 · 支持的字幕文件"
    url: "https://support.google.com/youtube/answer/2734698?hl=zh-Hans"
---

# 带时间码的字幕上传与文件格式

**字幕 → 视频 → 添加语言 → 字幕 → 添加**

- 选择**字幕文字的语言**。已有语言行时直接使用。若翻译功能集中在**语言**中，打开对应视频的字幕列。

- 有时间码时选**上传文件**，指定含时间信息并继续。仅需对齐的转写稿才选不含时间信息。

- 基础 `.srt` 用纯 UTF-8 保存，各条编号，时间写作 `00:00:01,250 --> 00:00:03,500`。条目间空一行，样式可能丢失。

![SRT → 00:00:01,250。VTT → 00:00:01.250。含时间码 → 保留原有时间](./assets/diagram.svg)

- 使用 `.vtt` 时保留 `WEBVTT` 文件头和空行，毫秒前用小数点。只改 SRT 扩展名无法转换语法。

- 选择文件并**保存**。预览首尾字幕。固定偏移通常来自起点不同，逐渐漂移则应检查剪辑版本或时间基准。

- 在编辑器校正时间，若仍是草稿则点击**发布**。翻译字幕可沿用原分段边界并替换文字。
