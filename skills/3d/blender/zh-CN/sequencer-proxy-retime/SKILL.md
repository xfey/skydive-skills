---
name: blender-sequencer-proxy-retime
title: "视频序列编辑器的代理、速度控制与片段时长"
description: "设置代理预览分辨率，按播放倍率计算源片段覆盖范围和时间线时长。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["视频序列编辑器", "代理", "速度控制", "慢动作", "VSE"]
sources:
  - title: "Blender 4.5 · 代理"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/video_sequencer/sequencer/sidebar/proxy.html"
  - title: "Blender 4.5 · 速度控制片段"
    url: "https://docs.blender.org/manual/zh-hans/4.5/video_editing/edit/montage/strips/effects/speed_control.html"
---

# 视频序列编辑器的代理、速度控制与片段时长

帧率相同时，时间线时长等于源时长除以播放倍率。0.5 倍速下，120 帧素材占用 240 帧。

- 在视频序列编辑器切到 **序列编辑器 & 预览**。预览区 **N → 视图** 把 4K 素材的 **代理渲染尺寸** 设为 **25%**，等待代理生成。

- 只选视频片段，在时间线按 **F3** 搜索 **速度控制**，在上方生成效果片段。

- 选效果片段，打开 **N** 侧栏的效果设置，选 **正片叠底(相乘)**，系数填 **0.5**。保持原时长只能看到前 60 帧素材。

![素材覆盖范围 · 120 帧 · 原速 · 120 帧 · 半速](./assets/setup-speed.svg)

- 将 **源片段** 右手柄向后延长 **120 帧**，效果随输入范围延长，素材后半段就能播完。

- 在快速运动中段对比开关 **插值** 的效果。相邻帧混合可能留下双边，声音需另行处理。

- 预览切回全分辨率检查边缘。若过早定格，按 **素材时长 ÷ 速度** 核算输入片段长度，剪掉多出的静帧。

![时间线长度 · 原片 · 120 帧 · 半速 · 240 帧](./assets/result-retime.svg)
