---
name: ableton-live-mpe-expression
title: "单音弯音、Slide 与 Pressure"
description: "逐音编辑 MPE 曲线，区分连续表情、起音力度和释放力度。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["MPE", "弯音", "纵轴", "压力"]
sources:
  - title: "Ableton · Live 12 · 编辑 MPE"
    url: "https://www.ableton.com/zh-cn/live-manual/12/editing-mpe/"
  - title: "Ableton · Live 12 · MIDI 工具"
    url: "https://www.ableton.com/zh-cn/live-manual/12/midi-tools/"
---

# 单音弯音、Slide 与 Pressure

MIDI 复音表情让同时发声的各音拥有独立曲线。支持 MPE 的乐器决定每种表情如何影响声音。

1. 录制时，在【设置 > Link, Tempo & MIDI】启用控制器输入的 `MPE`，轨道输入通道锁定为 `All Channels`。

2. 打开 MIDI Clip 的音符表情选项卡。选中音符显示其包络，其他音符变暗。手绘音符也能添加 MPE。

3. 直接在音符上编辑弯音，或显示 `Pitch Bend` 表情轨。单击线段添加折点，单击折点删除。

![一个音符内的连续表情](./assets/diagram.svg)

4. 拖动 `Slide` 和 `Pressure` 表情轨的折点，分别编辑纵轴信息和复音触后。力度与释放力度用独立标记调整。

5. 若要周期变化，在 `Transform > LFO` 中选择表情目标，调整 `Rate` 与 `Amount`，在表情编辑器查看曲线。
