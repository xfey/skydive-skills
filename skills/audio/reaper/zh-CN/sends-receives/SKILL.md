---
name: reaper-sends-receives
title: "拖建发送与选择取样位置"
description: "根据取样位置判断插入效果、推子和声像是否影响接收端。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["发送", "接收", "推子前", "推子后"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 49"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=49"
  - title: "REAPER Videos · Types of Sends"
    url: "https://www.reaper.fm/videos.php#q2doJ2NBpmE"
---

# 拖建发送与选择取样位置

1. 把源轨的 `Route`（I/O）按钮拖到目标轨面板。任一端都能打开 `Route`，源端发送与目标端接收控制同一条连接。

2. 也可选 `Add new send…` 或 `Add new receive…`。设好 `Audio` 两端通道对，纯音频返回选 `MIDI` → `None`。

3. `Pre-Fader (Pre-FX)` 在轨道插入效果之前取信号。改变发送轨的均衡或推子不会改变这路信号。

![三种发送路径](./assets/diagram.svg)

4. `Pre-Fader (Post-FX)` 包含插入效果，发送电平独立于轨道推子。用发送自身的控件调节平衡。

5. `Post-Fader (Post-Pan)` 跟随轨道电平和声像。共用混响时保留源轨直达通路，把返回轨的混响设成全湿声。

6. 在路由窗口将单路发送静音，可单独排查该路径。用移除按钮即可同时删除两端的连接。
