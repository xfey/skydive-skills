---
name: obs-studio-hybrid-mp4-remux
title: "混合 MP4 与 MKV 转封装"
description: "选择可恢复的录制路径，无需重新编码视频即可得到 MP4。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["混合 MP4 (.mp4)", "MKV", "录像转封装"]
sources:
  - title: "Hybrid MP4 & Hybrid MOV Formats"
    url: "https://obsproject.com/zh-cn/kb/hybrid-mp4"
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/zh-cn/kb/standard-recording-output-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
  - title: "OBS Studio 31.0 · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/UI/data/locale/zh-CN.ini"
---

# 混合 MP4 与 MKV 转封装

混合 MP4 在原文件内完成收尾。MKV 转封装保留原文件，另写一个包含相同编码流的容器。

1. 在`设置 > 输出`找到`录像格式`。`高级`模式下先进入`录制`并选`标准`。通用组合可选 H.264 视频与 AAC 音频。

2. OBS 30.2 引入混合 MP4。OBS 31 显示`混合 MP4 [测试版] (.mp4)`，新版为`混合 MP4 (.mp4)`。录制中分片写入，正常停止时补充索引供普通 MP4 读取器使用。

3. 混合录像中断后仍可能保留可读分片。传统`MPEG-4 (.mp4)`依赖正常收尾，中断后可能无法读取。

![混合格式收尾后得到一个 MP4，转封装则另保留 MKV](./assets/diagram.svg)

4. 需要独立原件时选`Matroska 视频 (.mkv)`。在`设置 > 高级 > 录制`开启`自动封装至 mp4 格式`，停止后自动转换。磁盘需能容纳两份文件。

5. 已有文件可打开`文件 > 录像转封装`，把 MKV 拖入`OBS 录像`，核对`目标文件`后点`转换封装`。转封装不会让剪辑器获得原本不支持的解码能力。
