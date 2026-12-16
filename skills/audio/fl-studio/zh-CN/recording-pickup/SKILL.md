---
name: fl-studio-recording-pickup
title: "录音输入与取音位置"
description: "只录声卡输入，或逐级包含内部路由、效果、均衡及推子动作。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["音频录制", "外部输入", "效果后", "监听"]
sources:
  - title: "Image-Line · Audio Recording"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/recording_audio.htm"
  - title: "Image-Line · Mixer Track Effects"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_trackprops.htm"
---

# 录音输入与取音位置

1. 在混音器（**F9**）打开插入轨 IN 菜单。单只话筒选一个单声道声卡输入，立体声信号选成对输入。点击 IN 旁的录音取音选择器。

2. 仅外部输入（EXT）录制声卡信号，电平由声卡决定。外部和混音器输入（MIX）还包含第 1 槽之前汇入的内部音频。

3. 效果后（FX）录入插入效果链，均衡后（EQ）还包含内置轨道均衡。两者都在轨道电平推子之前取音。

![外部 → 仅声卡输入 · 混合 → 第 1 槽之前 · 轨道后 → 效果 → 均衡 → 推子](./assets/diagram.svg)

4. 电平与声像后（LVL）跟随推子和声像。轨道后（POST）还包含轨道静音，因此将 POST 源轨静音会录入静音。

5. 外部输入监听选【预备录音时】，使用声卡直通监听时选【关闭】。点亮磁盘预备按钮，选择【录制 > 音频，作为音频剪辑录入播放列表】。
