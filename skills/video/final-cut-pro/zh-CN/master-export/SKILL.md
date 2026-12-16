---
name: final-cut-pro-master-export
title: "母版文件、HDR 元数据与范围导出"
description: "设定输出区间、母版编解码器与交付色彩空间。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["导出文件", "ProRes", "HDR10", "HEVC"]
sources:
  - title: "Apple · 导出最终母版文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver0192a47b8/mac"
  - title: "Apple · 导出文件和 Apple 设备目的位置"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver13664388c/mac"
  - title: "Apple · 导出 HDR 文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver504d31dd2/mac"
  - title: "Apple · 通过同时处理加速导出"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verd006aab15/mac"
---

# 母版文件、HDR 元数据与范围导出

导出文件取决于当前项目及选择范围。检视器媒体播放决定导出使用哪种媒体表示。

1. 按 **⌘2** 聚焦时间线。用 **I** 和 **O** 标出所需范围，或按 **⌥X** 清除范围以输出整个项目。检视器切回“优化/原始”。

2. 按 **⌘J** 确认帧速率与色彩空间。HDR10 使用 Rec. 2020 PQ 项目。在项目共享检查器中填写实测内容亮度级别及已知主显示器元数据。

![输出编解码器选择，导出文件、ProRes 422 HQ、4444 · 透明通道、HEVC · 交付](./assets/diagram.svg)

3. 选“文件 > 共享 > 导出文件 > 设置”。用“音频和视频”与 ProRes 422 HQ 制作 10 位母版。需保留 Alpha 时用 ProRes 4444。

4. 约三分钟以上且受支持的 H.264 或 HEVC 输出可用“允许导出分段”，将各段分配给可用媒体引擎。点按“下一步”前核对时长与色彩空间。
