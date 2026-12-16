---
name: capcut-freeze-cutout-reveal
title: "定格抠像与切点对位"
description: "用首帧定格抠像提前入场，让动画末帧的变换参数与下一段视频对齐。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [定格转场, 抠像入场, 智能抠像, 首帧, 关键帧]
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

# 定格抠像与切点对位

定格和入场视频取自同一源帧。固定定格尾端，调整左边缘即可改变动画时长，切点保持原位。

1. 主轨 A、B 首尾相接。选 B 按 **Cmd+C**（Windows **Ctrl+C**），移到时间线末尾空白处按 **Cmd+V**（Windows **Ctrl+V**）粘贴。停在副本首帧，点时间线上方的 **定格**。副本只保留生成的静帧。
2. 把定格裁到 **10 帧**，移到 A 最后 10 帧的上方，尾端紧贴 B 的起点。选定格，打开 `画面 > 抠像 > 智能抠像`。

![从 B 提取的定格覆盖 A 的末尾，在切点接回 B](./assets/bridge.svg)

3. 停在定格 **最后一个可见帧**，在 `画面 > 基础` 把 **缩放、位置** 设成与 B 首帧相同的数值，分别打关键帧。两层裁剪范围也要一致。
4. 回到定格首帧，将抠像层移到画布外，缩放试用结束值的 **90%**。在切点按 **← / →** 逐帧对照源帧、裁剪和位置大小。

![先锁定结束帧的变换，再偏移起始位置](./assets/poses.svg)
