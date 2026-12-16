---
name: obs-studio-audio-monitoring
title: "音频监听与输出路径"
description: "分别把源送往耳机、输出音轨或两者，避免桌面回采。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["音频监听", "监听设备", "监听并输出"]
sources:
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/zh-cn/kb/audio-mixer-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
  - title: "OBS Studio 31.0 · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/UI/data/locale/zh-CN.ini"
---

# 音频监听与输出路径

监听建立本地听音路径。输出路由把源送往勾选的录制或直播音轨。

1. 在`设置 > 音频`中选择`监听设备`，优先选桌面采集范围外的耳机端点。打开`编辑 > 高级音频设置`找到`音频监听`。

2. `关闭监听`让源继续送到指定输出音轨，OBS 不再本地回送。已能直接听到原设备时可用。

3. `仅监听(输出静音)`只送到监听设备。即使勾选音轨，这些音轨也不会直接收到该源信号。

![三种监听模式下耳机与输出音轨的信号分配](./assets/diagram.svg)

4. OBS 31 将双路模式称为`监听并输出`，新面板显示`监听已启用`。信号同时到达监听设备与所选`音轨`。

5. 如果`桌面音频`正在采集监听设备，就会再次录入返回信号，即使仅监听也可能被录进节目。可隔离监听端点或改为单独采集各应用。
