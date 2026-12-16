---
name: reaper-midi-recording
title: "MIDI 叠录、替换、触摸与锁定"
description: "判断新音符到来前后及演奏停顿期间，哪些原音符会保留。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["MIDI 叠录", "替换", "触摸", "锁定"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 73"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=73"
  - title: "REAPER Videos · MIDI Track Recording Modes"
    url: "https://www.reaper.fm/videos.php#9S89oKjUfvs"
---

# MIDI 叠录、替换、触摸与锁定

1. 让乐器轨进入录音预备。右键点录音按钮，在 `Input: MIDI` 下选设备和通道。开启输入监听以听到乐器。

2. 对工程内的 MIDI 对象打开 `Record: MIDI overdub/replace`。按 **⌘R**（**Ctrl+R**）录音。这组模式会改写现有 MIDI 内容。

3. `Record: MIDI overdub` 增加新音符，保留原音符。打开循环，每一遍都能往原节奏型里叠加一层。

![蓝色为新音符，绿色为原有音符](./assets/diagram.svg)

4. `Record: MIDI replace` 替换录音区间内所有通道的原音符，未按键的空档也会清空。

5. `Record: MIDI touch-replace` 在按键期间替换同通道重叠内容。两次触键之间的原音符会保留。

6. `Record: MIDI latch-replace` 从该通道收到的第一个音符开始替换，之后即使休止也持续替换，直到停止录音。
