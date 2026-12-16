---
name: capcut-freeze-cutout-reveal
title: "用下一镜首帧做人物定格入场"
description: "把下一镜首帧抠成人物定格，提前滑入上一镜，在切点接回真人动作。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [定格转场, 人物出场, 智能抠像, 首帧, 关键帧]
sources:
  - title: "剪映创作课堂"
    url: "https://www.capcut.cn/learning"
  - title: "剪映人物定格出场动画 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV15G411M7Wy/"
  - title: "Smooth Freeze Cutout Transition in CapCut PC · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=UEKjzDNIwok"
  - title: "How to Freeze Frame a Video in CapCut"
    url: "https://www.capcut.com/resource/how-to-freeze-frame-a-video-in-capcut"
---

# 用下一镜首帧做人物定格入场

让镜头 B 的人物提前出现在镜头 A 上。切到 B 时背景更换，人物从同一姿势开始运动。

1. 主轨 A、B 首尾相接。选 B 按 **Cmd+C**（Windows **Ctrl+C**），移到时间线末尾空白处按 **Cmd+V**（Windows **Ctrl+V**）粘贴。停在副本首帧，点时间线上方的 **定格**。副本只保留生成的静帧。
2. 把定格裁到 **10 帧**，移到 A 最后 10 帧的上方，尾端紧贴 B 的起点。选定格，打开 `画面 > 抠像 > 智能抠像`。

![从 B 提取的定格覆盖 A 的末尾，在切点接回 B](./assets/bridge.svg)

3. 停在定格 **最后一个可见帧**，在 `画面 > 基础` 把 **缩放、位置** 设成与 B 首帧相同的数值，分别打关键帧。两层裁剪范围也要一致。
4. 回到定格首帧，把人物拖出画面下沿，缩放调到结束值的 **90%**。若切点处人物跳动，用 **← / →** 逐帧对照切点两侧的姿势和构图。

![先锁定结束姿势，再把起点移到画面下方](./assets/poses.svg)
