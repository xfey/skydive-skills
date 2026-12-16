---
name: obs-studio-application-audio-routing
title: "全局设备与应用音频采集"
description: "分别采集桌面、麦克风和应用声音，避免重复录入同一播放信号。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["全局音频设备", "macOS 音频采集", "应用程序音频采集（测试）"]
sources:
  - title: "Application Audio Capture Guide"
    url: "https://obsproject.com/zh-cn/kb/application-audio-capture-guide"
  - title: "macOS Desktop Audio Capture Guide"
    url: "https://obsproject.com/zh-cn/kb/macos-desktop-audio-capture-guide"
  - title: "OBS Studio · win-wasapi · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/win-wasapi/data/locale/zh-CN.ini"
  - title: "OBS Studio · mac-capture · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/mac-capture/data/locale/zh-CN.ini"
---

# 全局设备与应用音频采集

同一集合内，全局设备跨场景持续工作。场景中的音频源随场景激活，也可通过引用复用。

1. 打开`设置 > 音频 > 全局音频设备`。常驻麦克风用`麦克风/辅助音频`，限特定场景则选`已禁用`并在对应场景添加输入。避免两处同时打开同一设备。

2. macOS 13 及以上配合 OBS 30 及以上，在`源`点 + 添加`macOS 音频采集`。`方式`选`桌面音频采集`，或选`应用音频采集`再指定应用。

3. Windows 10 2004 及以上或 Windows 11 可添加`应用程序音频采集（测试）`，用 WASAPI 按进程采集。指定`窗口`和`窗口匹配优先级`。音画合并时也可在支持的游戏或窗口源中勾选`采集音频 (测试)`。

![全局麦克风进入场景 A 和 B，应用音频仅进入 B](./assets/diagram.svg)

4. 用单独应用取代桌面混音时，将`桌面音频`设为`已禁用`。已单独采集的应用仍可能出现在桌面混音里。

5. Linux 可把应用路由到独立输出端，再用`音频输出采集(PulseAudio)`选择该设备，需要 PulseAudio 或相应兼容服务。
