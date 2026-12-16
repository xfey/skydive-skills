---
name: obs-studio-virtual-camera-routing
title: "虚拟摄像机输出选择"
description: "将输出、预览、指定场景或单个源送给使用摄像头的应用。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["虚拟摄像头", "输出类型", "输出选择"]
sources:
  - title: "Virtual Camera Guide"
    url: "https://obsproject.com/zh-cn/kb/virtual-camera-guide"
  - title: "Virtual Camera Troubleshooting"
    url: "https://obsproject.com/kb/virtual-camera-troubleshooting"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 虚拟摄像机输出选择

虚拟摄像机为其他应用提供视频。接收应用需要另外选择麦克风。

1. 在支持的版本中，点`控制按钮`内`启动虚拟摄像机`旁的齿轮。在`配置虚拟摄像头`中打开`输出类型`。接收应用若无法处理设备重启，先停用摄像机再换画面。

2. `程序（默认）`跟随正式输出及场景转场。`工作室模式`中对应的直播画面标为`输出`。

3. `预览`在工作室模式中传送待播场景。接收方能看到转场前的调整，可作独立排练画面。

![虚拟摄像机四选一，默认跟随正式输出](./assets/diagram.svg)

4. 选`场景`或`源`后，用`输出选择`固定一个合成画面或输入。单源输出不包含其他图层及场景项的摆放变换。

5. 点`启动虚拟摄像机`，在接收应用中选择 OBS 摄像设备。Linux 需要可用的 v4l2loopback 设备。`停止虚拟摄像机`可单独结束摄像输出，录制不受影响。
