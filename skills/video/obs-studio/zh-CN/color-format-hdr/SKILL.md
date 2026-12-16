---
name: obs-studio-color-format-hdr
title: "SDR 与 HDR 色彩格式及范围"
description: "让输出流程中的位深、传递函数、信号范围和编码器能力匹配。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["色彩格式", "色彩空间", "色彩范围", "P010", "HDR"]
sources:
  - title: "Video Capture Devices with HDR support"
    url: "https://obsproject.com/zh-cn/kb/video-capture-devices-with-hdr-support"
  - title: "Audio/Video Formats Guide"
    url: "https://obsproject.com/zh-cn/kb/audio-video-formats-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# SDR 与 HDR 色彩格式及范围

打开`设置 > 高级 > 视频`。像素格式描述采样的存储方式，色彩空间决定接收端如何解释，范围规定标称码值。

1. 常规 SDR 输出可将`色彩格式`设为`NV12 (8 位, 4:2:0, 2 个平面)`，`色彩空间`设为`Rec. 709`，`色彩范围`设为`常规 (Limited)`。这是兼容性较广的 H.264 组合。

2. 8 位亮度的常规范围为 16–235，`扩展 (Full)`为 0–255。把全范围按有限范围展开会截断暗部和高光，反之会抬高黑位、压低白位。

3. HDR 可选`P010 (10 位, 4:2:0, 2 个平面)`，并按目标选择`Rec. 2100 (PQ)`或`Rec. 2100 (HLG)`。10 位有限范围亮度为 64–940。P010 只规定精度，不能单独定义 HDR。

![分别使用 NV12 和 P010 的有限范围 SDR 与 HDR 组合](./assets/diagram.svg)

4. 采集设备应按输入信号解释色彩。混合合成时，`SDR 白电平`影响 SDR 素材的参考白，`HDR 标称峰值电平`设置 HDR 标称峰值亮度。

5. 选择支持 10 位的编码器，例如可用的 HEVC Main 10，并确认目标端支持 HDR。8 位 x264 输出无法承载这套 Rec. 2100 设置。
