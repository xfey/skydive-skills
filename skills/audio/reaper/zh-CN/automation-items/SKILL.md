---
name: reaper-automation-items
title: "自动化对象的循环、共享与 LFO 曲线"
description: "重复包络图案，调整变化深度而无需重画节点。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动化对象", "共享池", "低频振荡器", "振幅"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 383"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=383"
  - title: "REAPER Videos · Automation Items (Pooled)"
    url: "https://www.reaper.fm/videos.php#k7TlVPZhgds"
  - title: "Cockos · REAPER User Guide 7.86 · p. 384"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=384"
---

# 自动化对象的循环、共享与 LFO 曲线

1. 按 **V** 显示轨道音量包络。在线下方 **⌥ 拖动**（**Alt 拖动**）画出自动化对象。速度包络不支持此类对象。

2. 双击对象标题条打开 `Automation Item Properties`。开启循环并向右拉长边缘即可重复源内容。对一个周期的编辑会出现在每次重复中。

3. 在 `LFO shape` 选正弦或三角波。`Frequency` 设置源内周期数，`Baseline` 设中心，`Amplitude` 设摆幅。

![同一曲线，两种深度](./assets/diagram.svg)

4. **⌥ 拖动**（**Alt 拖动**）标题条边缘可伸缩图案。同样按键拖动标题条主体则滑移内部内容。

5. **⌘ 拖动**（**Ctrl 拖动**）标题条生成独立副本，**⌥⌘ 拖动**（**Ctrl+Alt 拖动**）生成共享节点修改的副本。

6. 在 **?** 的 `Main` 检查 `Options: Automation item baseline/amplitude edits affect pooled copies`。要独立编辑某个对象，运行 `Envelope: Remove automation items from pool (unpool)`。
