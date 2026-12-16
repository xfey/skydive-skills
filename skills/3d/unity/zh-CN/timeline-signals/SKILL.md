---
name: unity-timeline-signals
title: "信号轨道、发射标记与接收器响应"
description: "将时间标记连接到检视面板事件，控制跳播和循环时的发送。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["镜头序列", "Timeline", "Signal Track", "Signal Emitter", "Signal Receiver"]
sources:
  - title: "Timeline 1.8 · Use markers and signals for footsteps"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/wf-signals.html"
  - title: "Timeline 1.8 · Add tracks"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/trk-add.html"
---

# 信号轨道、发射标记与接收器响应

**Window → Sequencing → Timeline → + → Signal Track**

将时间标记连接到检视面板事件，控制跳播和循环时的发送。

- 打开 Playable Director 实例，把接收对象拖至轨道头，需要时添加 **Signal Receiver**。

- 将播放头移到事件时刻。用轨道 **⋮ → Add Signal Emitter**，选中轨道上方标记。

- 在检视面板点 **Create Signal**，或在 **Emit Signal** 选择已有资源。复用同一资源的标记共享信号身份。

![Emitter 时间标记 · Signal 共享资源 · Receiver 事件响应](./assets/controls.svg)

- 在绑定的 **Signal Receiver** 为该资源添加响应。将目标组件拖入事件行，从下拉列表选择可用功能。

- **Retroactive** 在起播位置越过标记时补发信号。**Emit Once** 避免 Playable Director 循环时重复发送该标记。

- 在播放模式跨过标记。两个实例响应不同时，对照同一信号资源的 Playable Director 绑定和接收器响应列表。
