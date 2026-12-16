---
name: obs-studio-media-vlc-playback
title: "媒体播放与 VLC 列表的可见性行为"
description: "源离开活动场景时，在重新开始、暂停和持续播放之间选择。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["媒体源", "VLC 视频源", "可见性行为"]
sources:
  - title: "Media Sources"
    url: "https://obsproject.com/zh-cn/kb/media-sources"
  - title: "OBS Studio · obs-ffmpeg · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-ffmpeg/data/locale/zh-CN.ini"
  - title: "OBS Studio · vlc-video · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/vlc-video/data/locale/zh-CN.ini"
  - title: "OBS Studio 31.0 · obs-ffmpeg · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/plugins/obs-ffmpeg/data/locale/zh-CN.ini"
  - title: "OBS Studio 31.0 · vlc-video · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/plugins/vlc-video/data/locale/zh-CN.ini"
---

# 媒体播放与 VLC 列表的可见性行为

在`源`点 +。OBS 31 中为`媒体源`和`VLC 视频源`，新版缩写为`媒体`和`VLC 视频`。

1. 单个片段勾选`本地文件`并浏览文件。网络流取消勾选后填`输入`。增大`网络缓冲`可平抑抖动，也会增加延迟。

2. `循环`反复播放片段。只播一遍时关闭它并开启`播放结束时不显示任何内容`，结束后露出下层，避免停在尾帧。

3. `当源变为活动状态时重新启动播放`让源再次激活时从头播放。`不活跃时关闭文件`释放资源，但重开文件可能延迟首帧。其他活动引用会让源保持激活。

![第 3 帧后隐藏，三种模式恢复时分别显示第 1、4、7 帧](./assets/diagram.svg)

4. 多片段播放需安装与 OBS 架构匹配的 VLC 并重启 OBS。在`播放列表`添加条目，分别设置`循环播放列表`与`随机播放列表`。

5. 在`可见性行为`选`不可见时停止, 可见时重启`可重新起播，选`不可见时暂停, 可见时取消暂停`可从原处继续，选`即使在不可见时也保持播放`则隐藏期间时间仍向前推进。
