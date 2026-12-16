---
name: ableton-live-warp-markers
title: "Warp 标记、分段速度与主导和跟随"
description: "对齐强拍，校正估算速度，用 Arrangement Clip 控制 Set 速度。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Warp 标记", "BPM", "速度主导"]
sources:
  - title: "Ableton · Live 12 · 音频 Clips，速度，Warping"
    url: "https://www.ableton.com/zh-cn/live-manual/12/audio-clips-tempo-and-warping/"
---

# Warp 标记、分段速度与主导和跟随

Warp 标记将采样位置固定到指定拍点。相邻标记的间距决定局部伸缩量。

1. 在 Clip 视窗启用 `Warp`，在采样编辑器中右键单击第一个强拍，选择【设置 1.1.1 到此处】。

2. 在音频工具面板的 `BPM` 查看原始速度（分段速度，常称 Seg. BPM）。若估速低一倍或高一倍，用 `×2` 或 `÷2` 修正。

3. 双击灰色伪 Warp 标记将其固定。按住 **⌘**（**Ctrl**）双击可同时固定两侧瞬态。将中间的标记拖到网格线上。

![节拍锚点与速度](./assets/diagram.svg)

4. 在 Arrangement 中将 `Follow` 切换为 `Lead`。Clip 按原速播放，驱动总轨道的速度自动化。多个主导 Clip 同时播放时，最下方的生效。

5. 右键单击速度参数，选择【取消速度同步自动化】，保留可编辑的速度曲线，并让所有主导 Clip 改为跟随。
