---
name: ableton-live-recombine-strum
title: "Recombine 属性重组与 Strum 扫弦"
description: "重新排列一项音符属性，或用曲线让和弦内各音依音高错开起音。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["变形工具", "Recombine", "Strum"]
sources:
  - title: "Ableton · Live 12 · MIDI 工具"
    url: "https://www.ableton.com/zh-cn/live-manual/12/midi-tools/"
---

# Recombine 属性重组与 Strum 扫弦

在 MIDI Clip 的 `Transform` 面板中，Recombine 重新分配已有数值，Strum 按音符在和弦中的高低计算起音偏移。

1. 选中音符，选择 `Recombine`，指定 `Position`、`Pitch`、`Duration` 或 `Velocity`。其他属性保留在原音符上。

2. `Shuffle` 打乱顺序，`Mirror` 反向排列，`Rotate` 循环移动。对 Position 开启 `Grid` 可改用网格单位计算步数。

3. 选中和弦，选择 `Strum`。`Low` 与 `High` 分别控制最低音和最高音。负值提前，正值推迟。

![低音与高音的起音偏移](./assets/diagram.svg)

4. 端点范围为网格宽度的 **−100% 至 +100%**。交换端点值即可反转扫弦方向。

5. `Tension` 为 **0%** 时中间各音等距起奏。弯曲曲线让起音集中到一端。关闭 `Auto` 后按 **⌘Enter**（**Ctrl+Enter**）应用。
