---
name: obs-studio-encoder-selection
title: "硬件编码器与 x264 负载"
description: "按平台选择支持目标编码格式的编码器，区分编码预设开销与渲染负载。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["VideoToolbox", "NVENC", "QSV", "AMF", "x264"]
sources:
  - title: "Recording Encoder Presets Guide"
    url: "https://obsproject.com/zh-cn/kb/recording-encoder-presets-guide"
  - title: "Advanced NVENC Options (31.0)"
    url: "https://obsproject.com/zh-cn/kb/advanced-nvenc-options"
  - title: "OBS Studio · mac-videotoolbox · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/mac-videotoolbox/data/locale/zh-CN.ini"
---

# 硬件编码器与 x264 负载

H.264、HEVC、AV1 描述码流格式。VideoToolbox、NVENC、Quick Sync 和 AMF 提供平台编码能力。可选组合取决于芯片、驱动和输出支持。

1. 打开`设置 > 输出`，将`输出模式`设为`高级`。在`直播`或标准`录制`中查看`视频编码器`。先确定平台或剪辑器可接受的编码格式。

2. macOS 在支持的设备上可选`苹果 VT H264 硬件编码器`或`Apple VT HEVC 硬件编码器`。`苹果 VT H264 软件编码器`虽然也有 Apple VT 前缀，实际使用软件编码。

3. Windows 常见 NVIDIA NVENC、Intel QSV 或 AMD AMF。Linux 视驱动与软件包可能提供 NVENC、QSV 或 VA-API。

![四种硬件编码选项及使用 CPU 的 x264](./assets/diagram.svg)

4. x264 在 CPU 上编码 H.264。将`CPU 使用预设（高 = 较少的 CPU占用）`调向更快档可减负。NVENC 的`预设`越靠近 P1 越快，越靠近 P7 每帧计算量越大。

5. 硬件编码能释放 CPU 时间，场景合成仍需 GPU。更换编码器前在`停靠窗口 > 统计`对比`由于渲染延迟错过的帧`与`由于编码延迟跳过的帧`。
