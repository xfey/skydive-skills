---
name: ableton-live-simpler-playback
title: "Simpler 经典、单次与切片播放"
description: "选择持续、松键与切片播放方式，切换自动切点和手动切点。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Simpler", "经典播放", "单次播放", "切片"]
sources:
  - title: "Ableton · Live 12 · Live 乐器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-instrument-reference/#simpler"
---

# Simpler 经典、单次与切片播放

将采样拖入 Simpler，在波形旁选择播放模式。模式决定音符长度如何影响播放。

1. 经典模式支持复音变调播放、ADSR 包络与持续循环。移动循环边界指定重复区段。

2. 单次播放为单音且不循环。`Trigger` 松键后继续播放，`Gate` 松键后按 `Fade Out` 的时长淡出。

3. 在切片模式选择 `Transient`，提高 `Sensitivity` 可增加切片，最多 **64** 个。按住 **⌥**（**Alt**）点击切点切换自动与手动状态。

![按键后的播放方式](./assets/diagram.svg)

4. `Beat` 按 `Division` 的节拍单位划分，`Region` 等分采样，`Manual` 通过双击创建切点。拖动可移动切点。

5. 在 `Playback` 中，`Mono` 只播放最新切片，`Poly` 允许重叠，`Thru` 从所选切点持续播放到采样结尾。
