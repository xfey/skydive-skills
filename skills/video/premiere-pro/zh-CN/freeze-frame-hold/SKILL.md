---
name: premiere-pro-freeze-frame-hold
title: "帧保持：整段定格与时间重映射"
description: "为整段剪辑指定保持帧，或在正常播放区间之间插入零速段。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["帧保持", "时间重映射", "定格", "速度"]
sources:
  - title: "使用 Premiere 中的时间重映射冻结片段中的帧 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/file-organization/freeze-a-frame-for-a-portion-of-a-clip-using-time-remapping.html"
  - title: "在 Premiere 中冻结视频帧 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-speed/freeze-a-video-frame-for-the-duration-of-a-clip.html"
  - title: "在 Premiere 中使用时间重映射更改剪辑速度 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-speed/change-clip-speed-and-duration-using-time-remapping.html"
  - title: "Slow Motion, Speed Ramps and Freeze Frames | Premiere Pro Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2018/3/28/slow-motion-speed-ramps-and-freeze-frames-premiere-pro-tutorial"
---

# 帧保持：整段定格与时间重映射

**帧保持选项**让整个剪辑显示同一帧。**时间重映射**可在一个连续剪辑内创建长度可调的定格区。

1. 拉高视频轨，右键剪辑选**显示剪辑关键帧 > 时间重映射 > 速度**，用 **← / →** 定位要保持的帧。

2. 在速度线上按住 **Cmd** 单击（Windows **Ctrl** 单击）。下拖关键帧到 **0%**，按住 **Option+Cmd**（Windows **Alt+Ctrl**）向右拖该速度关键帧，建立定格区。

![速度为零时保持同一源帧](./assets/hold.svg)

3. 定格秒数等于 **0%** 区间帧数除以序列帧率。例如在 24 fps 下，12 帧定格持续半秒。

4. 移动定格边界改变持续时间，给后续画面留出片尾空间。链接的音频保持原播放速度。

5. 整段定格用**剪辑 > 视频选项 > 帧保持选项**。启用帧保持，选**入点**、**出点**或指定源时间码。

![定格区间与恢复播放](./assets/label.svg)
