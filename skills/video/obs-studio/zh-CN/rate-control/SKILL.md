---
name: obs-studio-rate-control
title: "CBR、VBR、CQP 与 CRF 码率控制"
description: "选择码率目标或质量目标，根据实测吞吐量估算录像体积。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["CBR", "VBR", "CQP", "CRF"]
sources:
  - title: "Advanced Recording Settings Guide"
    url: "https://obsproject.com/zh-cn/kb/advanced-recording-settings-guide"
  - title: "Recording Encoder Presets Guide"
    url: "https://obsproject.com/zh-cn/kb/recording-encoder-presets-guide"
  - title: "OBS Studio · obs-nvenc · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-nvenc/data/locale/zh-CN.ini"
  - title: "OBS Studio · obs-x264 · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-x264/data/locale/zh-CN.ini"
---

# CBR、VBR、CQP 与 CRF 码率控制

在`设置 > 输出`选`高级`。在`直播`或标准`录制`页选择编码器。控制模式和名称取决于编码器。

1. 直播平台要求稳定上行时用 CBR。新版 NVENC 选`比特率控制 > 恒定比特率（CBR）`并填`比特率`。为音频和传输开销保留上行余量。

2. VBR 允许复杂画面使用更多比特。NVENC 的`可变比特率（VBR）`同时设置平均目标与`最大比特率 (0 = 级别限制)`。峰值过高仍可能超出上行能力。

3. 本地录制可用 CQP（NVENC 的`恒定 QP`）指定量化参数，或在 x264 的`码率控制`中用`CRF`按感知质量分配码量。文件大小随运动与噪声变化。

![三种控制策略下码率随时间的变化示意](./assets/diagram.svg)

4. H.264 的 CQP 或 CRF 可从 **16–23** 试起。数值越小通常画质越高、文件越大。不同编码器的同一数值不代表相同画质。

5. 按十进制估算，**GB = 总平均码率（Mb/s）× 秒数 / 8000**。总码率 20 Mb/s 录一小时约 9 GB，另加封装开销。
