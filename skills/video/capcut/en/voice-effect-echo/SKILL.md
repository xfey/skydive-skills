---
name: capcut-voice-effect-echo
title: "Voice filters and tempo-synced echo"
description: "Apply a voice filter to a separate copy and control echo spacing and attenuation with clip offsets and volume."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Voice changer, Voice filters, echo, pitch, delay]
sources:
  - title: "How To Change Voice In CapCut PC (Fast Edit Tutorial) – Quick & Easy Guide · Edit in a Minute"
    url: "https://www.youtube.com/watch?v=i-eCQEJPTGk"
  - title: "CapCut PC: Add Echo & Reverb to Voiceovers (Easy Preset Guide) · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=WYa-tYXtwcs"
  - title: "【剪映教程2】电脑版｜手把手教你视频剪辑基本方法，如何生成字幕，变声工具的使用方法（ 小白教程） · Memory Story DC"
    url: "https://www.youtube.com/watch?v=B2Ce_6hUZCU"
  - title: "剪映电脑版教学（二）｜如何添加音乐和音效｜如何消音｜如何变音 · Yenz Lee_岩哲"
    url: "https://www.youtube.com/watch?v=pe_RkbZFea8"
---

# Voice filters and tempo-synced echo

Preserve the dry signal on its own track. For an eighth-note delay, divide **30 by BPM** to get seconds. At 120 BPM the delay is **0.25 s**.

1. Duplicate the source audio. Split the copy with **Cmd+B** (Windows **Ctrl+B**) at each end of the target phrase. Remove unused sections and trim leading silence.

2. Select the isolated audio and open `Voice changer > Voice filters`. Choose a voice with a pitch shift and no built-in delay. Compare it against the original before duplicating.

![Two progressively quieter repeats spaced six frames apart](./assets/tracks.svg)

3. Offset two filtered copies by **0.25 s** and **0.50 s** from the dry onset. Use separate tracks for overlapping tails. At 24 fps these offsets equal **6 and 12 frames**.

4. Under `Basic > Volume` lower the copies by **9 dB** and **15 dB** relative to the original. Fade out the second before the next syllable. For a built-in **Echo** filter keep one copy only.
