---
name: obs-studio-recording-splits-chapters
title: "录像分割、命名与章节标记"
description: "按时间、大小或快捷键分割文件，也可在混合录像内设置导航点。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动分割文件", "文件名格式", "分割录制文件"]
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

# 录像分割、命名与章节标记

分割会在同一次录制中开始写新文件。章节则在当前文件内加入导航点。

1. 在`设置 > 输出`将`输出模式`设为`高级`。打开`录制`，把`类型`设为`标准`。用`录像路径`指定各段的保存位置。

2. 开启`自动分割文件`。选择`按时间分割`并输入`分割时间`，或选`按大小分割`并输入`分割大小`。实际分界可能落在随后合适的关键帧。

3. 需要手动划分时选`仅手动分割`，在`设置 > 快捷键`绑定`分割录制文件`。分割后录制会话保持活动。

![按相同时长、相同大小与手动边界分割录像](./assets/diagram.svg)

4. 打开`设置 > 高级 > 录制`，在`文件名格式`中加入日期和时间。例如 `%CCYY-%MM-%DD_%hh-%mm-%ss` 可将开始时刻区分到秒。

5. 只需一个带导航点的文件时选混合 MP4。OBS 31 绑定`添加章节标记 (仅限混合 MP4)`，新版绑定`添加章节标记 (仅限混合 MP4/MOV)`。播放器或剪辑器需支持显示章节。
