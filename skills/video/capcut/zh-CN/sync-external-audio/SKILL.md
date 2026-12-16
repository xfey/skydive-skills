---
name: capcut-sync-external-audio
title: "视音频对齐与外录漂移校正"
description: "按波形同步外录，区分并修正固定偏移与累积漂移。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [视音频对齐, 外录, 音画不同步, 波形, 漂移]
sources:
  - title: "How to Sync Audio and Video: 7 Easy Solutions You Should Know"
    url: "https://www.capcut.com/resource/how-to-sync-audio-and-video"
  - title: "How to Auto Sync Video and Audio in CapCut PC · CapCut How To"
    url: "https://www.youtube.com/watch?v=wsWThmxUfi0"
  - title: "【剪映专业版2023】强大的剪映\"视音频对齐\"功能，极大提高了多机位/分镜拍摄后期制作的效率。同样适用单机位+独立录音的解决方案。 · 老胡油管研究院"
    url: "https://www.youtube.com/watch?v=mCpI5H__k4Y"
---

# 视音频对齐与外录漂移校正

对比首尾两处对应波峰。偏差相同可整段平移，偏差随时长增加则分段校正。

1. 把相机视频和 WAV 分轨放好，展开轨道看清机内声和外录波形。框选两段，右键点 **视音频对齐**。

2. 放大时间线，分别比较开头和结尾波形的起始陡坡。偏移量一致时关闭 **自动吸附**，整体拖动 WAV，使两处都对齐。

![三处停顿之后的累计移动量](./assets/tracks.svg)

3. 若末尾慢三帧，找出偏差分别达到一、二、三帧的位置。只选 WAV，在这三处附近的停顿按 **Cmd+B**（Windows **Ctrl+B**） 分割。后三段分别提前 **1、2、3 帧**，从停顿处裁掉重叠的静音。

4. 将机内录音的 **音量** 拉到底。试听接缝后框选视频和校正后的音频，右键 **创建组合**，方便同步移动。
