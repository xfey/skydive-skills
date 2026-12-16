---
name: capcut-srt-round-trip
title: "SRT import, timing correction and caption export"
description: "Diagnose a fixed offset or a changed cut, adjust caption blocks and deliver clean video plus a timed subtitle file."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [SRT, Import file, Caption export, subtitles, timing]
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

# SRT import, timing correction and caption export

SRT stores text and cue times. Styling and standalone text layers do not travel with the file. Export a clean video separately for switchable subtitles.

1. Use `Captions > Add captions > Import file` (older builds `Text > Local captions`). Choose the UTF-8 SRT and add it to the timeline once, starting at project zero.

2. Compare the first, middle and last cues to speech. If every cue appears a second late, select the subtitle blocks together and move them one second left. Keep video and audio locked.

![Only cues two and three move one second earlier](./assets/tracks.svg)

3. If sync changes after a removed intro or cutaway, move only the later group. Trim the cue crossing the edit by dragging its edges. Split long text at a natural pause.

4. In **Export** enable **Caption export** and select **SRT** where available. Export the file with captions active. Then hide the caption track for the video pass. Plain TXT drops the cue times.
