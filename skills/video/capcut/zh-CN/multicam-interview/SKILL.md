---
name: capcut-multicam-interview
title: "多机位同步与机位切换"
description: "用音频或片段标记创建多机位片段，切换画面时保持独立音轨连续。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [多机位剪辑, 创建多机位片段, 音频同步, 机位同步, 切机位]
sources:
  - title: "Multicam Editing Made Simple: Create Multi Camera Source Sequences"
    url: "https://www.capcut.com/resource/multicam-editing"
  - title: "How to Edit Multi Cam Sequences Easily on CapCut | Mac & PC · Junius Ong"
    url: "https://www.youtube.com/watch?v=1mBPWtozuaQ"
  - title: "剪映Capcut可以多機位剪輯了，教學奉上！剪下7.0新功能，多機位剪輯真的好用嗎？使用流程演示，問題分析。 · 虚空光影CosmosFilm"
    url: "https://www.youtube.com/watch?v=2y6pUs_awIM"
---

# 多机位同步与机位切换

**音频** 按共同的波形特征同步。**第一个标记** 按各素材手动指定的同一时刻对齐，适用于缺少可用原声的机位。

1. 在 **媒体** 中多选机位素材，右键 **创建多机位片段**，同步方式选 **音频**。若命令在时间线上，先框选机位片段再操作。点 **创建**。

2. 手动同步时，在各素材找到同一动作帧，分别选中片段按 **M**。去掉更早的片段标记，创建时改选 **第一个标记**。

![切换机位时独立录音轨保持锁定](./assets/tracks.svg)

3. 生成的片段放上主轨。需要连续外录时，按波形对齐机内声和外录，关闭机内声并锁定外录轨。

4. 在播放器开启 **多机位**，按机位数量选分屏布局。播放中点击目标窗口，在播放头处生成切点。切换时机有误可按 **Cmd+Z**（Windows **Ctrl+Z**）撤销并重放该段。
