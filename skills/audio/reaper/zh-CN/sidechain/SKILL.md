---
name: reaper-sidechain
title: "用 3/4 通道驱动 ReaComp 侧链"
description: "用另一轨控制检测电平，只压缩主信号通道对。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["ReaComp", "侧链", "辅助输入", "检测器"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 343"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=343"
  - title: "REAPER Videos · Drag and Drop Sidechains"
    url: "https://www.reaper.fm/videos.php#qL7qRzFGrkI"
  - title: "Cockos · REAPER User Guide 7.86 · p. 342"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=342"
---

# 用 3/4 通道驱动 ReaComp 侧链

1. 在需要降低电平的轨道上添加 `ReaComp`，将该轨的 `Route > Track channels` 设为至少四个通道。

2. 将触发轨的 `Route` 拖到接收轨面板。发送的 `Audio` 从 1/2 接到 3/4，`MIDI` 设为 `None`。

3. 要让触发强度独立于推子，选 `Pre-Fader (Post-FX)`。希望触发强度随混音改变，选 `Post-Fader (Post-Pan)`。

![两路输入，一路输出](./assets/diagram.svg)

4. 打开 ReaComp 引脚连接器。主输入读取 1/2，辅助输入读取 3/4，立体声输出写回 1/2。

5. 把 `Detector input` 设为 `Auxiliary Input L+R`。将 `Threshold` 调到触发峰值以下，`Ratio` 调到 1:1 以上。播放时观察增益衰减。

6. 缩短 `Attack` 可加快压低速度，延长 `Release` 可减缓恢复。接收轨的父级输出保持 1/2，使触发信号独立。
