---
name: powerpoint-video-bookmarks
title: "视频启动方式、书签与触发播放"
description: "通过形状启动视频，或让幻灯片动画与视频时间点同步。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [视频, 播放, 添加书签, 触发器, 播放媒体]
sources:
  - title: "插入和播放电脑中的视频文件 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/insert-and-play-a-video-file-from-your-computer"
  - title: "Add bookmarks to points of interest in audio and video clips | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/add-bookmarks-to-points-of-interest-in-audio-and-video-clips"
  - title: "触发动画效果 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/trigger-an-animation-effect"
  - title: "在 PowerPoint 中剪裁视频、音乐剪辑或声音剪辑 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/trim-a-video-music-clip-or-sound-clip-in-powerpoint"
---

# 视频启动方式、书签与触发播放

用`插入 > 视频`插入本地 H.264/AAC 编码的 MP4。在`播放 > 开始`中，**按单击序列**随放映步骤启动，**自动**接在前序步骤后，**在单击时**等待单击视频本身。

1. 要从独立按钮启动，在**动画窗格**选视频的**播放**效果。Windows 若缺少该项，用`动画 > 添加动画 > 媒体 > 播放`添加。将`触发器 > 单击`指向按钮。

2. 要在片中设置提示，暂停到目标帧，选`播放 > 添加书签`。进度条上出现标记，选中标记可**删除书签**。

![播放、在书签处、动画](./assets/video-bookmarks.svg)

3. 给接收提示的对象添加动画，选中效果行，用`动画 > 触发器 > 在书签处`指定视频和书签。播放到标记时触发。

4. Mac 的书签触发需桌面版 Microsoft 365。在线视频没有本地剪裁控件。用**剪裁视频**时让书签落在保留区间内。
