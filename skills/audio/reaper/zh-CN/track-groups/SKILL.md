---
name: reaper-track-groups
title: "轨道编组与 VCA 主控跟随"
description: "联动多个控件，或保留各轨推子位置并叠加自动化增益偏移。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["VCA 主控", "VCA 跟随", "轨道编组矩阵"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 107"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=107"
  - title: "REAPER Videos · VCAs or VCA Lead & Follow Tracks"
    url: "https://www.reaper.fm/videos.php#G-aZE97PD4w"
---

# 轨道编组与 VCA 主控跟随

1. 打开 `View > Track Grouping Matrix` **⌥⌘G**（**Ctrl+Alt+G**）。右键点轨名编辑分配，成员都选同一个组号。

2. 推子联动时，控制轨勾选 `Volume Lead`，其余轨勾选 `Volume Follow`。每轨同时启用两种角色即可双向控制。

3. 分别设置 `Mute Lead`、`Pan Lead` 或 `Media/Razor Edit Lead` 及对应的 `Follow` 角色。只编组推子时，其他轨道的剪辑仍然独立。

![VCA 增益叠加（dB）](./assets/diagram.svg)

4. 要保留跟随轨推子位置，在 0 dB 的控制轨启用 `VCA Lead`，各混音轨启用 `VCA Follow`。无需建立音频发送。

5. 为主控轨音量写入自动化。主控降低 3 dB 时每条跟随轨都降低 3 dB，各自的音量包络仍然有效。

6. 若希望偏移作用于插件输入，在矩阵中为跟随轨启用 `Flag: VCA follow is pre-FX`（编组窗口中为 `VCA pre-FX follow`）。这样也会改变压缩器的输入电平。
