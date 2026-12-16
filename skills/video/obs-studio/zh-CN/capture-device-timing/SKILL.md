---
name: obs-studio-capture-device-timing
title: "视频采集设备的缓冲与输入范围"
description: "协商摄像机模式，平衡延迟与抖动，正确解释输入视频电平。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["视频采集设备", "缓冲", "色彩范围"]
sources:
  - title: "Video Capture Sources"
    url: "https://obsproject.com/zh-cn/kb/video-capture-sources"
  - title: "OBS Studio · mac-avcapture · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/mac-avcapture/data/locale/zh-CN.ini"
  - title: "OBS Studio · win-dshow · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/win-dshow/data/locale/zh-CN.ini"
---

# 视频采集设备的缓冲与输入范围

设备设置用于解释输入帧。输出色彩设置在后续阶段作用于整个合成画面。

1. 在`源`点 + 添加`视频采集设备`。macOS 先选`设备`。若提供`使用预设`，取消勾选后可直接指定`分辨率`、`帧率`和`输入格式`。

2. Windows 将`分辨率/帧率 类型`设为`自定义`。选择设备支持的`分辨率`、帧率与`视频格式`组合。压缩格式可能允许 USB 传输更高帧率。

3. `缓冲`先选`自动检测`。`启用`可平滑不均匀的帧间隔，但会增加延迟。低延迟需求可试`禁用`。macOS 部分设备提供`使用缓冲`。

![8 位亮度标称范围 16–235 与 0–255](./assets/diagram.svg)

4. Windows 的`色彩范围`应与输入一致。8 位亮度下，`常规 (Limited)`将 16–235 映射到黑白两端，`扩展 (Full)`使用 0–255。把有限范围当作全范围会抬高黑位。

5. Windows 的`当不显示时禁用`可释放闲置设备。若重新锁定信号较慢，快速切换时可关闭此项。Linux 的 V4L2 选项随驱动而异。
