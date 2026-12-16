---
name: capcut-repair-one-sided-audio
title: "Audio channel mapping and dual-mono separation"
description: "Route one recorded channel to both ears or duplicate a stereo recording to mix two microphones independently."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Audio channels, one-sided audio, dual mono, stereo, microphone]
sources:
  - title: "Fix Audio Playing On One Side | CapCut PC Tutorial · Himel 356"
    url: "https://www.youtube.com/watch?v=le9m3WWDXWU"
  - title: "Fix Left or Right Audio Channel Issues in CapCut PC (2026) · GraphixGrove"
    url: "https://www.youtube.com/watch?v=Y2fLjxq1NLw"
  - title: "剪映Capcut四大聲音處理方法：讓你秒變百靈鳥。音訊模組進過一年的更新迭代，已經趨於成熟。口播IP製作必修技能！ · 虚空光影CosmosFilm"
    url: "https://www.youtube.com/watch?v=jcjEO2_3kdQ"
  - title: "如何利用剪映制作左右声道✓#剪映 · 小楓葉🍁"
    url: "https://www.youtube.com/watch?v=1QQ5r4ZUcmc"
---

# Audio channel mapping and dual-mono separation

Check which input carries the intended signal. Copying one side to both outputs produces centered mono and replaces the other side’s content on that clip.

1. Select the recording. In `Audio > Basic` find **Channels** or **Audio channels**. If it is attached to a video, right-click **Extract audio** to process the sound independently.

2. For a good left mic and empty right channel, choose the mapping that copies **Left → Right**. Both outputs now carry the left source. Reverse the direction for a right-only mic.

![Left and right inputs duplicated to independent dual-mono tracks](./assets/tracks.svg)

3. For two speakers duplicate the original before mapping and align starts exactly. On A fill both sides from left, on B fill both from right. Mute the untouched stereo copy.

4. Solo each track by muting the other. Lower the idle mic under the other person’s lines with **Volume** keys to control room bleed. Leave stereo music untouched.
