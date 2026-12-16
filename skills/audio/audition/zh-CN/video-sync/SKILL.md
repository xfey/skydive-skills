---
name: audition-video-sync
title: "视频参考轨道与逐帧定位"
description: "通过匹配的 SMPTE 标尺、帧对齐和视频时间码叠加将音频对准画面。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["视频", "时间显示", "SMPTE", "对齐到帧"]
sources:
  - title: "在 Adobe Audition 中导入和使用视频剪辑 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/video-and-surround-sound/importing-video-video-clips.html"
  - title: "在 Adobe Audition 中选择音频和音频范围 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/selecting-audio.html"
  - title: "使用 Adobe Audition 录制和编辑音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/importing-recording-and-playing/recording-audio.html"
---

# 视频参考轨道与逐帧定位

每个会话的顶部视频轨道只容纳一个视频剪辑。下方的配套音频剪辑可独立移动。

1. 在多轨中定位播放头，选`多轨 > 插入文件`，选择视频文件。用`窗口 > 视频`查看画面。

2. 按住 **⌘**（Ctrl）单击视频及其音频剪辑可一起移动。单独编辑声音时取消选中视频。

![参考视频 · 每个会话一个视频剪辑 · 帧网格 · 匹配 SMPTE 帧速率 · 定位音频 · 对齐起音](./assets/diagram.svg)

3. 在`视图 > 时间显示`选与视频帧速率一致的 SMPTE 格式。开启`编辑 > 对齐 > 对齐到帧`，让位置落在画面帧边界。

4. 在视频首选项开启**调整音频剪辑时预览视频帧**。拖动音频剪辑，按预览帧和蓝色虚线定位起音。

5. 右键视频面板设置时间码叠加。**会话**以会话开始时间为基准，**媒体**读取文件内部时间码。
