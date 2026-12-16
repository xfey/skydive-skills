---
name: reaper-oversampling
title: "效果链与单插件过采样"
description: "提高非线性插件的处理采样率，判断效果链和实例同时设置时的实际速率。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["过采样", "插件实例", "效果链", "采样率"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 340"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=340"
  - title: "Cockos · REAPER User Guide 7.86 · p. 117"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=117"
---

# 效果链与单插件过采样

1. 停止播放，打开轨道 `FX` 窗口，选中处理器。右键点名称找到 `FX instance oversampling` 和 `Chain oversampling`。

2. 要单独处理一个非线性插件，选 `FX instance oversampling > Oversample up to 88.2k/96k`。工程为 44.1 或 48 kHz 时，该插件处理速率加倍。

3. 更高的处理速率可减少失真或饱和处理产生的混叠。匹配电平试听，并在 `View > Performance Meter` 查看 CPU 开销。

![48 kHz 工程取较高倍率](./assets/diagram.svg)

4. 选 `Chain oversampling` 可提高整条效果链的处理速率。每个插件取 REAPER 整链设置与实例设置中的较高值。

5. 48 kHz 工程中，整链设为 96 kHz、实例设为 192 kHz 时，该实例按 192 kHz 处理。插件自带的内部过采样另行计算，还会增加运算量。

6. 改变整链速率后重新播放。两层都选 `No oversampling` 即恢复工程采样率。最终渲染采样率在输出设置里另选。
