---
name: reaper-multi-item-midi
title: "多对象 MIDI 显示与编辑权限"
description: "叠加参考音符，解锁多个声部一起编辑，并指定新事件写入的位置。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["MIDI 编辑器", "轨道列表", "当前对象", "事件筛选"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 266"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=266"
  - title: "Cockos · REAPER User Guide 7.86 · p. 265"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=265"
---

# 多对象 MIDI 显示与编辑权限

1. 在 `Preferences > Editing Behavior > MIDI Editor` 将 `One MIDI editor per` 设为 `Project`，选择 `Open all selected MIDI items`。选中多个 MIDI 对象，双击其中一个进入共用编辑器。

2. 在 MIDI 编辑器的动作列表运行 `Contents: Show/hide track list`。展开轨名前的箭头，查看各个对象。

3. 用眼睛列显示参考对象，保持锁闭。可以看到参考音符，编辑仅影响已解锁的内容。

![三个操作层级](./assets/diagram.svg)

4. 点击其他声部的锁图标允许编辑。拖动右键跨声部框选音符，一起移动或移调。

5. 点击色块旁的当前对象列。绿色箭头标出接收新绘制事件的唯一对象。成为当前对象后也会自动可见且可编辑。

6. 解锁后若看不到音符，检查编辑器的通道筛选及 `Show only events that pass filter`。仅切换可见性无法绕过事件筛选。
