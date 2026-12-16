---
name: capcut-srt-round-trip
title: "SRT 本地字幕导入、校时与导出"
description: "区分整体偏移和剪辑改动，移动字幕片段，分别导出无字视频和带时间码的字幕文件。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [本地字幕, SRT, 字幕导出, 时间码, 外挂字幕]
sources:
  - title: "How to Edit Subtitles in CapCut and Fix Their Timing"
    url: "https://www.capcut.com/resource/how-to-edit-subtitles-in-capcut"
  - title: "How to Import SRT LRC and ASS Subtitles in CapCut for Windows PC · David Mbugua"
    url: "https://www.youtube.com/watch?v=PHyzxofiWo0"
  - title: "How to Save or Export SRT Subtitles from CapCut for Windows PC and Mac · David Mbugua"
    url: "https://www.youtube.com/watch?v=5ls7EGBYaM4"
  - title: "【剪映電腦版教程】如何使用剪映识别并导出视频字幕SRT和TXT文件！史上最简单的方法 · 小麥Nana"
    url: "https://www.youtube.com/watch?v=UJhax0gehnc"
---

# SRT 本地字幕导入、校时与导出

SRT 保存字幕文字和逐句时间码，项目样式和普通文本层不会随文件传递。需要可开关的字幕时，另导出无字视频。

1. 打开 `文本 > 本地字幕 > 导入字幕`，有独立字幕栏的版本从 **字幕** 进入。选 UTF-8 编码的 SRT，从时间线零点添加一次。

2. 比对开头、中间、结尾三处口播。如果全部晚一秒，锁住音画轨，框选字幕片段一起往左移一秒。

![第二、三句各提前一秒，第一句不动](./assets/tracks.svg)

3. 只在删片头或某次跳剪之后错位，就只移动切口之后的字幕。跨切口的字幕拖边缘收短，长句在自然停顿处分开。

4. 在 **导出** 中勾选 **字幕导出**，支持时选 **SRT**。先保留字幕轨导出字幕文件，再隐藏字幕轨导出无字视频。纯 TXT 不含逐句时间码。
