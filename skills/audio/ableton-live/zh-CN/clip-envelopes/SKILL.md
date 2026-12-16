---
name: ableton-live-clip-envelopes
title: "Clip 调制与独立循环包络"
description: "叠加相对调制与绝对自动化，为包络设置独立循环长度。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Clip 包络", "调制", "取消链接"]
sources:
  - title: "Ableton · Live 12 · Clip 包络"
    url: "https://www.ableton.com/zh-cn/live-manual/12/clip-envelopes/"
  - title: "Ableton · Live 12 · 自动化与包络编辑"
    url: "https://www.ableton.com/zh-cn/live-manual/12/automation-and-editing-envelopes/"
---

# Clip 调制与独立循环包络

红色自动化指定绝对值。蓝色调制以当前参数值或自动化值为基础进行相对变化。

1. 在 Clip 视窗打开包络选项卡，通过装置选择器和控制选择器定位混音器或装置参数。

2. Session Clip 可在选择器下方切换自动化与调制。Arrangement 中在轨道编辑自动化，在 Clip 视窗编辑调制。

3. 调制轨道音量时，包络低谷会衰减当时的电平。若自动化逐渐淡出，同一调制图形会产生越来越低的峰值。

![四次 Clip 循环内的音量](./assets/diagram.svg)

4. 包络与 Clip 链接时跟随其时序和 Warp 标记变化。切换为 `Unlinked` 后，包络可独立设置起点、终点和循环。

5. 三小节包络与四小节 Clip 同时起循环，每 **12 小节**重新对齐。关闭包络循环可让包络只扫过一次。
