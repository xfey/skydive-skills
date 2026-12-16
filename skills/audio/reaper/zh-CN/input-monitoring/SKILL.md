---
name: reaper-input-monitoring
title: "输入录音、监听与录制轨道输出"
description: "区分实际写入文件的信号和耳机中听到的信号。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["录音", "监听", "输入效果", "输出"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 60"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=60"
  - title: "REAPER Videos · Audio Track - Recording Modes"
    url: "https://www.reaper.fm/videos.php#HqKjC0W9eLE"
---

# 输入录音、监听与录制轨道输出

1. 打开 `Preferences > Audio > Device` 选择声卡。若驱动提供首末输入设置，把要用的通道包含在范围内。

2. 点红色录音预备按钮，再右键点它。单个接口选 `Input: Mono`，一对接口选 `Input: Stereo`。单支话筒选立体声时只录到一侧。

3. 选 `Record: input (audio or MIDI)`。`Input FX` 的处理会录进文件，普通轨道效果仍可在回放时调整。

![录音取样点](./assets/diagram.svg)

4. 用扬声器按钮开启 `Monitor Input`。若通过声卡直接监听，关闭软件监听可避免听见另一份延迟信号。

5. 选 `Record: disable (input monitoring only)`，轨道保持录音预备，可实时处理输入，也不会生成录音对象。

6. 要录下处理结果，在 `Record: output` 中选立体声或单声道，留意所选模式是否在推子前取样。按 **⌘R**（**Ctrl+R**）录音，按 **空格** 停止。
