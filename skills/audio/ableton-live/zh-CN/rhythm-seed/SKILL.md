---
name: ableton-live-rhythm-seed
title: "Rhythm 与 Seed 生成工具"
description: "生成重复步进节奏，或用音区、密度与复音数限制随机音符。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["生成工具", "Rhythm", "Seed"]
sources:
  - title: "Ableton · Live 12 · MIDI 工具"
    url: "https://www.ableton.com/zh-cn/live-manual/12/midi-tools/"
---

# Rhythm 与 Seed 生成工具

Clip 视窗的 `Generate` 面板向时间选区或循环区域写入音符。新音符可替换重叠位置的已有音符。

1. 选择 `Rhythm`。设置 `Steps`（最多 **16** 步）和 `Step Duration`。八个十六分音符步长的音型在 4/4 一小节内重复两次。

2. `Density` 设置每组音型的起音数，`Pattern` 选择分布，`Shift` 以整步为单位移动节奏。

3. `Split` 控制一步拆成两步的几率。`Freq` 按音符数指定重音间隔，设为 **1** 时每个音都是重音。

![网格与生成限制](./assets/diagram.svg)

4. 改用 `Seed` 在限定范围内随机生成音高、音长与力度。`Voices` 限制同时发声的音符数，`Density` 的效果受当前网格影响。

5. 关闭 `Auto` 后可先调参数，再按 **⌘Enter**（**Ctrl+Enter**）生成。撤销只影响音符，工具设置保留。
