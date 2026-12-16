---
name: audacity-envelope
title: "包络增益与控制点"
description: "绘制可调电平斜坡，限定衰减区间，并将音量变化渲染为采样。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["包络工具", "音量增强", "混音并渲染"]
sources:
  - title: "Audacity Manual · Envelope Tool"
    url: "https://manual.audacityteam.org/man/envelope_tool.html"
  - title: "Audacity Manual · Tracks Menu: Mix"
    url: "https://manual.audacityteam.org/man/tracks_menu_mix.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 包络增益与控制点

振幅包络随时间对波形施加增益。每个控制点的上下手柄共同调节同一增益。

1. 按 **F2** 启用 `包络工具`。在目标段首尾单击，用两点固定周围电平。

2. 在内部再加两点并向中心线拉低。相邻高低点的水平间隔越大，渐变越长。

3. 拖外侧手柄可将增益限制在原振幅以内。内侧手柄可把包络推到原振幅以上。

![外侧定位点 原增益，内部控制点 四点下凹，渲染后信号 包络变平](./assets/diagram.svg)

4. 把点拖出轨道即可删除。要紧靠已有点加点，先在远处建立，再平移到位。

5. 按 **F1** 后播放仍受包络控制。`轨道 > 混音 > 混音并渲染` 将增益写入音频并重置包络。
