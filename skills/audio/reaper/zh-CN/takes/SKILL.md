---
name: reaper-takes
title: "切换录音版本与分段选编"
description: "在同一对象中保留多次录音，切开后逐段选择要播放的版本。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["录音版本", "裁剪", "分割", "合成"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 161"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=161"
  - title: "REAPER Videos · Comping Takes"
    url: "https://www.reaper.fm/videos.php#9zyld5BicWQ"
---

# 切换录音版本与分段选编

1. 打开 `Actions > Show action list…`（**?**，`Main`），运行 `Options: New recording splits existing items and adds takes (default)`。在未启用固定分道的轨道上反复录制同一段。

2. 在 `Options > Overlapping recording behavior` 选 `Do not add lanes`。按 **⌘L**（**Ctrl+L**）打开 `Options > Show all takes (when room)`，拉高轨道。同一对象内的各行共用左右边界。

3. 点某个版本使其生效。选中对象后按 **T** 切到下一个，按 **⇧T**（**Shift+T**）切回上一个，轨道收窄后也能操作。

![分段选择版本](./assets/diagram.svg)

4. 把光标放在交接处按 **S**，对象内的所有版本一起分割。分别点击切点两侧要播放的版本。

5. 在 `Item properties`（**F2**）里关闭 `Play all takes` 可只听当前版本。开启后会叠加所有版本，电平可能升高。

6. 右键选 `Take > Crop to active take`，选中对象只保留当前版本。要分行独立编辑，在 `Main` 运行 `Take: Explode takes on selected tracks to fixed lanes`。
