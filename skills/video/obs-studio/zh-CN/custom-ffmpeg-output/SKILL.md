---
name: obs-studio-custom-ffmpeg-output
title: "自定义 FFmpeg 输出与编解码器映射"
description: "将录制音轨送到文件或网址，区分混流器参数与编码器参数。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["自定义输出 (FFmpeg)", "容器格式", "关键帧间隔（帧）", "SRT"]
sources:
  - title: "SRT Protocol Streaming Guide"
    url: "https://obsproject.com/zh-cn/kb/srt-protocol-streaming-guide"
  - title: "Audio/Video Formats Guide"
    url: "https://obsproject.com/zh-cn/kb/audio-video-formats-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 自定义 FFmpeg 输出与编解码器映射

自定义 FFmpeg 输出占用录制路径。混流器把编码流组合为目标端需要的容器。

1. 在`设置 > 输出`将`输出模式`设为`高级`。打开`录制`，把`类型`改成`自定义输出 (FFmpeg)`。标准录制控件会被替换，`回放缓存`也会禁用。

2. `FFmpeg 输出类型`选`输出到文件`写入本地，选`输出到 URL`送往网络。填写对应路径或地址。若 SRT 接收端要求 MPEG-TS，在`容器格式`选 mpegts。

3. 选择兼容的`视频编码器`与`音频编码器`。`显示所有编码器（即使可能不兼容）`会扩大列表，但不保证混流器或接收端支持。要省略某路流可选`禁用编码器`。

![将视频和编号音轨封装后写入文件或发送到网址](./assets/diagram.svg)

4. 在`音轨`选择已通过`编辑 > 高级音频设置`分配的编号。多轨需两端都支持。`关键帧间隔（帧）`按帧计，30 fps 下 2 秒应填 **60**。

5. 容器参数填`混流器设置（如果有）`，编码参数填`视频编码器设置（如果有）`或`音频编码器设置（如果有）`。即使目标是网址，也用`控制按钮 > 开始录制`启动此输出。
