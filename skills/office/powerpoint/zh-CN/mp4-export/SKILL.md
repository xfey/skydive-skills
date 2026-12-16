---
name: powerpoint-mp4-export
title: "MP4 导出质量、旁白与页面时长"
description: "按逐页录制的计时或统一间隔生成线性视频。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [MP4, 创建视频, 导出, 录制的计时]
sources:
  - title: "在 PowerPoint for Mac 中将演示文稿另存为电影文件或 MP4 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/save-a-presentation-as-a-movie-file-or-mp4-in-powerpoint-for-mac"
  - title: "将演示文稿转换为视频 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/turn-your-presentation-into-a-video"
  - title: "使用旁白和幻灯片计时来录制幻灯片演示 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/training/record-a-slide-show-with-narration-and-slide-timings"
---

# MP4 导出质量、旁白与页面时长

Mac 选`文件 > 导出 > 文件格式 > MP4`。Windows 用`文件 > 导出 > 创建视频`，保存时选择 **MPEG-4 视频**。

1. Mac 选择**质量**，Windows 选择分辨率。16:9 下全高清为 1920 × 1080，支持超高清时为 3840 × 2160。宽高各加倍，每帧像素数变为四倍。

2. 选择**使用录制的计时和旁白**保留配音同步。**在每张幻灯片上花费的秒数**为没有计时的页面提供默认值。

![录制的计时、默认间隔、MP4](./assets/mp4-export.svg)

3. 不用录制计时时，各页采用指定间隔。视频无法单击触发或跳转分支，可把交互步骤改为定时动画或连续页面。

4. Mac 视频导出可能忽略录制旁白之外的嵌入媒体，部分效果呈现也会不同。Windows 可能跳过旧式链接媒体。导出后可定位到包含这些内容的片段检查回放。
