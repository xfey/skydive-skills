---
name: ableton-live-audio-to-midi
title: "和声、旋律与鼓的 MIDI 转换"
description: "选择识别方式，修正音符起点，区分转写与采样切片。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["音频转 MIDI", "和声", "旋律", "鼓"]
sources:
  - title: "Ableton · Live 12 · 将音频转换为 MIDI"
    url: "https://www.ableton.com/zh-cn/live-manual/12/converting-audio-to-midi/"
---

# 和声、旋律与鼓的 MIDI 转换

右键单击音频 Clip，按音高结构选择命令，生成带识别音符和乐器的 MIDI 轨道。

1. 【将和声转换到新的 MIDI 轨道】可同时识别多个音高。查看重叠音符中是否混入泛音。

2. 【将旋律转换到新的 MIDI 轨道】跟踪单条音高线，适用于起音清晰的单音素材。

3. 【将鼓转换到新的 MIDI 轨道】区分底鼓、军鼓和踩镲的击打，并加载鼓机架。

![音频如何转成音符](./assets/diagram.svg)

4. 转换旋律或鼓之前，在原音频中添加、移动或删除瞬态标记，修正识别出的音符起点。

5. 若要触发原音频，使用【切片到新的 MIDI 轨道】。按瞬态、Warp 标记或节拍划分，切片数不能超过 **128** 条链。
