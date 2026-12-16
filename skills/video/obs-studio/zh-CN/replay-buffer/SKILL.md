---
name: obs-studio-replay-buffer
title: "回放缓存时长与即时保存"
description: "估算滚动缓存所需内存，在保持缓存运行的同时保存刚过去的片段。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["回放缓存", "回放时长上限", "保存回放"]
sources:
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/zh-cn/kb/standard-recording-output-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 回放缓存时长与即时保存

回放缓存在内存中保留最近的编码数据。保存会写出已有的过去片段，缓存继续运行。

1. 打开`设置 > 输出`。`高级`模式下先选择标准`录制`，再到`回放缓存`勾选`开启回放缓存`。`自定义输出 (FFmpeg)`会禁用此功能。

2. 设置`回放时长上限`，例如 30 秒。若提供`最大内存`，为码率峰值留出余量。先达到的限制决定能保留多久。

3. 数据量估算为 **MB = 总码率（Mb/s）× 秒数 / 8**。20 Mb/s 缓存 30 秒约需 75 MB，另有管理开销。可变码率和关键帧间距都会影响片段时长。

![20 Mb/s 时最近 30 秒约占 75 MB](./assets/diagram.svg)

4. 在`设置 > 快捷键`绑定`保存回放`。事件前点`控制按钮 > 启动回放缓存`，事件结束后按保存键。刚启动的缓存只能保存已采集的时长。

5. 文件写入录像目录。`设置 > 常规 > 直播时自动启动回放缓存`可随直播启动缓存。`关闭回放缓存`会丢弃未保存的历史，应先保存所需区间。
