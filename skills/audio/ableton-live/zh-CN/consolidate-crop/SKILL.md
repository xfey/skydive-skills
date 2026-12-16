---
name: ableton-live-consolidate-crop
title: "合并 Clip 与裁剪 Clip 采样"
description: "按轨道渲染时间选区，或缩短单个 Clip 引用的采样。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["合并", "裁剪 Clip 采样", "采样编辑器"]
sources:
  - title: "Ableton · Live 12 · Arrangement 界面"
    url: "https://www.ableton.com/zh-cn/live-manual/12/arrangement-view/"
  - title: "Ableton · Live 12 · Clip 视窗"
    url: "https://www.ableton.com/zh-cn/live-manual/12/clip-view/#cropping-clips"
---

# 合并 Clip 与裁剪 Clip 采样

合并以 Arrangement 的时间选区为界，裁剪针对 Clip 内部的源采样。

1. 框选多个 Clip 及其间隔。选择【编辑 > 合并】或按 **⌘J**（**Ctrl+J**），每条含素材的轨道各生成一个 Clip。

2. 合并音频会把 Warp、移调等 Clip 属性渲染到新采样。轨道效果器及其自动化仍可实时调整。

3. 对于未循环的 Clip，放好开始和结束标记，在采样编辑器右键选择【裁剪 Clip 采样】。

![新采样保留的范围](./assets/diagram.svg)

4. 开启循环时，裁剪从 Clip 开始和循环开始两者中较早的位置起，到循环结束处止。

5. 需要指定精确范围时，在编辑器内框选时间，右键选择【裁剪 Clip 采样到时间选区】，生成较短的新采样。
