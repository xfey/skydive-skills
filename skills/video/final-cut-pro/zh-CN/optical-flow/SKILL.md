---
name: final-cut-pro-optical-flow
title: "自动速度、光流与流畅慢动作"
description: "按素材帧率选择直接使用实拍帧或生成中间帧。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["光流", "速率符合", "帧采样"]
sources:
  - title: "Apple · 更改片段速度"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver40b00150/mac"
  - title: "Apple · 符合帧大小和帧速率"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver3363b44e/mac"
  - title: "Apple · 播放慢动作片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver5daf09b7a/mac"
  - title: "Apple · 添加自然运动模糊效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vere9e6e7891/mac"
---

# 自动速度、光流与流畅慢动作

120 fps 素材放入 30 fps 项目，每个输出帧对应一帧实拍画面，速度为 30 ÷ 120 = 25%。

1. 在检视器下方选“重新定时 > 自动速度”逐帧播放。四秒素材此时占十六秒。

2. 若不同帧速率需保持实时速度，用“视频检查器 > 速率符合 > 帧采样”。仅帧速率不同时显示该部分。

![补一帧的三种方式，最近的帧、帧融合、光流](./assets/diagram.svg)

3. 减速后打开“重新定时 > 视频质量”。“最近的帧”重复帧，“帧融合”混合相邻帧，可能出现重影。

4. “较好（光流）”估算帧间运动。按 **⌃R** 渲染，再用 **← →** 逐帧查看遮挡处边缘是否扭曲。

5. 在搭载 Apple 芯片的 Mac 上，“流畅慢动作”选用“最好（机器学习）”。复杂运动可采用此方式，分析耗时更长。

6. 在搭载 Apple 芯片的 Mac 上使用第 13 版时，可在“视频检查器”勾选“自然运动模糊”，为变速画面添加运动模糊。每次拖动滑块调整用量后都需要重新渲染。
