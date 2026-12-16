---
name: obs-studio-multitrack-video
title: "多轨视频的带宽与编码路数"
description: "规划多路视频编码的上行总量，区分音轨分配与平台转码。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["多轨视频", "最大串流带宽", "最大视频轨道数"]
sources:
  - title: "Transcodes / Transcoding"
    url: "https://obsproject.com/zh-cn/kb/transcodes-transcoding"
  - title: "Encoding Performance Troubleshooting"
    url: "https://obsproject.com/kb/encoding-performance-troubleshooting"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 多轨视频的带宽与编码路数

支持此功能的平台可要求 OBS 同时发送多档视频画质。本地每档都占用编码能力和上行带宽。

1. 在`设置 > 直播`选择支持的平台，按要求连接账户。开启平台提供的多轨选项，例如 Twitch Enhanced Broadcasting。可用性取决于平台和硬件。

2. `最大串流带宽`与`最大视频轨道数`保留`自动`可交由平台协商，也可取消自动选择，分别限制上行总量和画质档数。

3. 视频各档若为 6、3、1 Mb/s，则仅视频就需 **10 Mb/s**，另加音频和传输开销。此例用于计算总和，实际档位由平台确定。

![三档本地视频码率合计 10 Mb/s，未计额外开销](./assets/diagram.svg)

4. 在`停靠窗口 > 统计`区分编码跳帧和网络丢帧。编码吃紧时减少轨道数上限，上行吃紧时降低总带宽上限。

5. `编辑 > 高级音频设置`中的音轨列选择声音混音。平台转码则在远端根据接收的流生成其他画质，无需额外占用本地编码会话。
