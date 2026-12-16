---
name: capcut-beat-speed-ramp
title: "曲线变速与节拍对齐"
description: "用自定义控制点调节速度和区间时长，变速后将两个目标帧分别对齐音频标记。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [曲线变速, 自定义, 变速卡点, 慢动作, 踩点]
sources:
  - title: "剪映创作课堂"
    url: "https://www.capcut.cn/learning"
  - title: "视频剪辑｜剪映电脑版曲线变速的玩法 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1Nz5VzNEKG/"
  - title: "Speed Ramping + Beat Sync on CapCut PC · ESHAN EDITZ 2.0"
    url: "https://www.youtube.com/watch?v=5Sl5FuK-vhQ"
  - title: "How to Do Velocity on CapCut and Make Your Videos Pop"
    url: "https://www.capcut.com/resource/how-to-do-velocity-on-capcut"
---

# 曲线变速与节拍对齐

控制点的纵向位置决定倍速，横向间距决定变速覆盖的素材范围。改动曲线会改变目标帧在时间线上的位置。

1. 选中音频，在两个节拍波形的起点分别按 **M** 打标记，再锁定音频轨。
2. 选中视频，打开 `变速 > 曲线变速 > 自定义`。播放头移到第一个目标帧，点 **+** 加控制点，向下拖到 **0.5 倍**。
3. 相邻两点分别设 **2 倍、1.5 倍**，首尾保留 **1 倍**。两侧点向内靠拢可缩短慢放段。60 帧素材在 30 帧时间线降到 **0.5 倍**，仍能逐帧取到不同的原帧。

![五个控制点控制加速、慢放和速度恢复](./assets/ramp.svg)

4. 变速后按 **← / →** 重新找准第一个目标帧。整段移动上轨视频，使该帧贴合第一处标记。
5. 调整两个目标帧之间的速度点。第二个目标帧偏晚就抬高该点，偏早则压低。每次调整后复查两个标记。

![变速后把两个目标帧对齐固定节拍](./assets/beats.svg)
