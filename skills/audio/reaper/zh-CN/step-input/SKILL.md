---
name: reaper-step-input
title: "用 MIDI 键盘或功能键步进输入"
description: "无需实时录音，在编辑光标处逐步输入音高并控制步长。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["步进输入", "功能键", "音符长度"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 263"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=263"
  - title: "REAPER Videos · Step Recording MIDI Keys"
    url: "https://www.reaper.fm/videos.php#gUMc243NxSM"
---

# 用 MIDI 键盘或功能键步进输入

1. 插入 MIDI 对象并双击打开。把编辑光标放在对象内，保持停止播放。

2. 在 MIDI 编辑器选 `Options > Use all MIDI inputs for step recording`。用接入的 MIDI 键盘弹一个音，在光标处插入音符。

3. 在走带栏旁设置网格与音长。两者均设 1/8 可输入连续八分音符。每次输入后插入点向前推进。

![按八分音符步进](./assets/diagram.svg)

4. 使用电脑键盘时选 `Options > Use F1-F12 for step recording`。功能键默认控制媒体时可同时按 **Fn**。

5. 点左侧钢琴键 C，将 **F1** 映射到该 C。此时 **F2** 输入升 C，**F3** 输入 D。点击其他基准音可整体移调。

6. 重新定位光标可留出休止，修改网格可改变步长。结束后关闭同一选项，恢复按键原有功能。
