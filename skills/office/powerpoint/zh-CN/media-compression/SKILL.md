---
name: powerpoint-media-compression
title: "压缩媒体与保留播放轨道"
description: "选择视频质量档位，了解剪裁数据、备用音轨和内嵌字幕的处理方式。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [压缩媒体, 全高清, 剪裁视频, H.264, AAC]
sources:
  - title: "压缩媒体文件 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/compress-your-media-files"
  - title: "在 PowerPoint 中剪裁视频、音乐剪辑或声音剪辑 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/trim-a-video-music-clip-or-sound-clip-in-powerpoint"
  - title: "插入和播放电脑中的视频文件 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/insert-and-play-a-video-file-from-your-computer"
---

# 压缩媒体与保留播放轨道

Windows 打开`文件 > 信息 > 媒体大小和性能 > 压缩媒体`。它处理嵌入的录制内容和剪辑，外部链接的源影片未存入文稿。

1. 选择**全高清 (1080p)**、**高清 (720p)** 或**标准 (480p)**。16:9 下对应宽度为 1920、1280 和约 854 像素，低档位舍弃更多细节。

2. `播放 > 剪裁视频`限制播放区间。随后压缩可移除已剪掉的部分，进度对话框列出各项节省的空间。

![全高清 (1080p)，高清 (720p)，标准 (480p)](./assets/media-compression.svg)

3. 压缩会移除内嵌字幕和备用音轨。需要保留时另存源副本。关闭前若有**压缩媒体 > 撤消**可恢复原始媒体。

4. Mac 没有**压缩媒体**命令。可先在外部生成较小的 H.264 视频并配 AAC 音频，再用`视频格式 > 更改视频`替换，或重新插入文件。
