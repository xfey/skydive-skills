---
name: capcut-caption-highlights
title: "Auto captions, shared styling and keyword animation"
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

# Auto captions, shared styling and keyword animation

**Apply to all captions** links caption styles. A separate text clip has independent timing and keyframes and is excluded from caption export.

1. Open `Captions > Auto captions`, choose the spoken language and click **Generate**. Correct names in the caption list. Trim cue edges against the waveform so each phrase appears on its first syllable.
2. Select a long cue and enable `Text > Basic > Apply to all captions`. Adjust font, size, **Stroke** and vertical position. Leave space for the extra text line. Export complete captions now if you need an SRT.

![Cue edges aligned with spoken phrases before batch styling](./assets/cues.svg)

3. Disable **Apply to all captions**. Move the keyword from its cue into `Text > Add text`. Set a contrasting fill and trim the new clip from the word’s onset to the end of the cue.
4. Click the **Scale** diamond on the text clip. Try **85% → 112% → 100%** at frames **0, 3, 6**. The middle value controls overshoot and the last interval controls settling time.

![The keyword overshoots and settles while the main line stays fixed](./assets/pop.svg)
