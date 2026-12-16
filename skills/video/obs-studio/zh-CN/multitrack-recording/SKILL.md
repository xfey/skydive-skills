---
name: obs-studio-multitrack-recording
title: "六音轨录制与独立音源"
description: "录制完整混音，同时保留麦克风、桌面和通话的独立音轨供剪辑。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["音轨", "高级音频设置", "录制", "MKV"]
sources:
  - title: "Multiple Audio Track Recording Guide"
    url: "https://obsproject.com/zh-cn/kb/multiple-audio-track-recording-guide"
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/zh-cn/kb/standard-recording-output-guide"
---

# 六音轨录制与独立音源

OBS 有两层选择。混音器分配源到音轨编号，录制输出决定哪些编号的混音写入文件。

1. 在`设置 > 输出`将`输出模式`设为`高级`。打开`录制`，选择`类型 > 标准`，在`录像格式`选`Matroska 视频 (.mkv)`。

2. 在录制页勾选音轨 **1–4**。到音频页按轨设置码率和名称（若支持）。第 5、6 轨可留作备用。

3. 打开`编辑 > 高级音频设置`，在`音轨`取消多余默认勾选。麦克风选 **1+2**，桌面选 **1+3**，通话选 **1+4**。每列汇总所勾选的行。

![第 1 轨为混音，第 2 至 4 轨分别保留麦克风、桌面和通话](./assets/diagram.svg)

4. 用不同设备端点或按应用采集，避免桌面源含通话声。矩阵无法拆分已在上游混合的声音。

5. 多数播放器一次播放一条音轨。一般播放选第 1 轨，剪辑时若叠加第 2–4 轨，应静音第 1 轨以免重复混音。
