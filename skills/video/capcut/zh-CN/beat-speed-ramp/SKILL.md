---
name: capcut-beat-speed-ramp
title: "用曲线变速把腾空瞬间卡在重拍上"
description: "用自定义曲线控制起跳和落地速度，变速后再把最高点对齐音乐鼓点。"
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

# 用曲线变速把腾空瞬间卡在重拍上

以跳跃镜头为例，让人物在重拍上腾空。60 帧素材放进 30 帧时间线，降至 **0.5 倍**仍能逐帧取到不同的原始画面。

1. 选中音乐片段，停在底鼓波形刚抬起的位置，按 **M** 打标记。再给落地要踩的下一记重拍打标记。
2. 选视频，打开 `变速 > 曲线变速 > 自定义`。把播放头停在腾空最高点，若该处没有控制点，点 **+** 加点，向下拉到 **0.5 倍**。
3. 把前后相邻的点分别调到 **2 倍、1.5 倍**，首尾保留 **1 倍**。相邻两点越靠近最低点，慢放段越短。

![起跳加速、腾空慢放、落地再次加速的五点曲线](./assets/ramp.svg)

4. 变速会改变片段时长。重新逐帧找到最高点，整段拖动上方视频轨的素材，让这一帧对齐第一个标记，音乐轨保持原位。
5. 落地晚于第二个标记，就抬高最低点右侧的加速点。落地偏早则压低该点，保留起跳段的速度。

![腾空和落地分别对齐两次鼓点](./assets/beats.svg)
