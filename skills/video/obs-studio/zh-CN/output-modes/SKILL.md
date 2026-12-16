---
name: obs-studio-output-modes
title: "简单与高级输出模式"
description: "选择复用直播编码或独立设置录像画质和音轨。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["输出模式", "简单", "高级", "录像质量"]
sources:
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/zh-cn/kb/standard-recording-output-guide"
  - title: "Advanced Recording Settings Guide"
    url: "https://obsproject.com/zh-cn/kb/advanced-recording-settings-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 简单与高级输出模式

在`设置 > 输出`中，`输出模式`决定编码、录制和音轨控件的呈现方式。停止活动输出后可修改被锁定的字段。

1. 选`简单`可指定直播的`视频码率`、`音频码率`和可用编码器。文件另设`录像路径`与`录像格式`。

2. `录像质量`选`与串流画质相同`可复用直播编码。`高质量, 中等文件大小`或`近似无损的质量, 大文件大小`允许本地画质超过直播码率限制，可能需要第二路编码。

3. 选`高级`后分别进入`直播`和`录制`选项卡。在录制页把`类型`设为`标准`，再选`(使用直播编码器)`或独立的`视频编码器`。

![复用直播编码和单独选择录像编码器的两条路径](./assets/diagram.svg)

4. 用录制页音轨复选框决定文件包含的音轨，直播页单独选直播音轨。在`音频`页按轨配置音频码率。

5. 要联动启动可勾选`设置 > 常规 > 直播时自动录制`。`停止直播后继续录制`决定直播结束时是否继续录制。
