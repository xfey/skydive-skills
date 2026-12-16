---
name: obs-studio-stream-service-reconnect
title: "推流服务器、直播延迟与重连"
description: "配置平台或自定义推流地址，区分直播延迟与重连间隔。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["直播", "服务器", "直播延迟", "自动重连"]
sources:
  - title: "Stream Connection Troubleshooting"
    url: "https://obsproject.com/kb/stream-connection-troubleshooting"
  - title: "SRT Protocol Streaming Guide"
    url: "https://obsproject.com/zh-cn/kb/srt-protocol-streaming-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 推流服务器、直播延迟与重连

直播页选择目标，输出页描述编码信号，高级页管理延迟缓存和断线重试。

1. 在`设置 > 直播`选择`服务`。支持的平台可用`连接账户 (推荐)`或`使用推流码`。选择就近的`服务器`，或使用平台提供的自动选择。

2. 自定义 RTMP 选`自定义...`。将接收地址填入`服务器`，流标识填入`推流码`。只有服务要求另行登录时才勾选`使用身份认证`。

3. 在`设置 > 输出`按平台要求设置编码格式、视频码率和关键帧间隔。在音视频总码率之外为协议开销留出空间。

![编码视频经过延迟缓存后送到服务器](./assets/diagram.svg)

4. 在`设置 > 高级`开启`直播延迟`，用`延迟时间`设定编码后暂存时长。10 Mb/s 的流延迟 20 秒约需 25 MB 数据缓存。

5. 在`自动重连`中设`重连尝试间隔`和`最大重试次数`。`重新连接时保持截止点 (增加延迟)`可保持重连前后的缓存连续性，代价是增加延迟。重试间隔只决定何时再次尝试连接。
