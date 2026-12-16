---
name: capcut-caption-highlights
title: "Batch-style captions and punch in one keyword"
description: "Correct auto captions by phrase, apply a shared style and animate one word on its own text layer."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [auto captions, Apply to all captions, keyword highlight, subtitles, text animation]
sources:
  - title: "How to Edit Subtitles in CapCut and Fix Their Timing"
    url: "https://www.capcut.com/resource/how-to-edit-subtitles-in-capcut"
  - title: "Why Aren't Auto Captions Working in CapCut?"
    url: "https://www.capcut.com/help/auto-captions"
  - title: "CapCut Captions Masterclass · Creative Suite Tutorials"
    url: "https://www.youtube.com/watch?v=t5yFQJy9ZLM"
  - title: "十六集 如何批量处理字幕 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1uG411i7DP/"
---

# Batch-style captions and punch in one keyword

Use a single accent word on a short caption. For “Hold the pose”, keep “Hold the” on the caption track and animate “pose” underneath.

1. Open `Captions > Auto captions`, choose the spoken language and click **Generate**. Correct names in the caption list. Trim cue edges against the waveform so each phrase appears on its first syllable.
2. Select the longest caption. In `Text > Basic` enable **Apply to all captions**, set white semibold type with a dark **Stroke**, and position it high enough for one extra line below.

![Cue edges aligned with spoken phrases before batch styling](./assets/cues.svg)

3. Turn off **Apply to all captions**. Remove “pose” from that cue and use `Text > Add text` to put it in yellow on the second line. Trim the new text from the word’s onset to the end of the cue.
4. Keyframe **Scale** on the new text at **85% → 112% → 100%** on frames **0, 3, 6**. Standalone text is outside the caption track. For a complete subtitle file, export the corrected captions before removing the word in step 3.

![The keyword overshoots and settles while the main line stays fixed](./assets/pop.svg)
