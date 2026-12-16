---
name: capcut-karaoke-lyrics
title: "Auto lyrics and keyframed karaoke highlighting"
description: "Use Auto lyrics for phrase timing and a masked color copy to follow uneven syllables."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Auto lyrics, karaoke, mask, highlight, syllables]
sources:
  - title: "How To Use Auto Lyrics PC CapCut | Quick & Easy · Tutorial Library"
    url: "https://www.youtube.com/watch?v=o71-15yjcaQ"
  - title: "CapCut PC Tutorial: How to Create Lyrics or Karaoke Video | Step-by-Step Guide · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=FoqZbaA5Tn0"
  - title: "剪映电脑版 - 制作卡拉OK效果的几种方法：入场动画/歌词识别/字幕模板 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=Fb_y_bsf4Is"
---

# Auto lyrics and keyframed karaoke highlighting

Auto lyrics provides phrase timing. A moving mask on a second text layer controls highlight progress within each phrase, including held notes.

1. Select the song and use `Captions > Auto lyrics` (some builds `Text > Auto lyrics`). Correct the line and align its start to the first sung sound. For an editable overlay, copy that line to `Text > Add text`, match its timing and hide the original lyric cue.

2. Keep the base text white. Duplicate it directly above, disable shared styling and change the copy to yellow. Match font, tracking, position and duration exactly.

![Mask progress in percent pauses between frames eight and sixteen](./assets/curve.svg)

3. Right-click the yellow text and **Create compound clip**. Add `Video > Mask > Horizontal`, turn the boundary vertical, and reveal the left side. Start just before the first glyph.

4. Keyframe the mask edge at each syllable. For a held note add two identical positions before moving on. Keep feather narrow so the white line remains crisp ahead of the sweep.
