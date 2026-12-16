---
name: capcut-dialogue-music-ducking
title: "Level dialogue and duck music under speech"
description: "Isolate speech when needed, normalize dialogue clips and build a four-point music dip around each phrase."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [audio ducking, Normalize loudness, vocal isolation, volume, voice-over]
sources:
  - title: "Loudness Normalization: Fix Uneven Volume"
    url: "https://www.capcut.com/tools/loudness-normalization"
  - title: "How to Add Keyframes in CapCut PC (2025) – Complete Guide"
    url: "https://www.capcut.com/resource/how-to-add-keyframes-in-capcut"
  - title: "CapCut Audio Ducking Tutorial · Metics Media+"
    url: "https://www.youtube.com/watch?v=UwkwhHNJaa8"
  - title: "如何快速统一音量 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV18P411h7bj/"
---

# Level dialogue and duck music under speech

Treat each sentence as one dip. Music that rises between every two words competes with the next syllable.

1. Keep speech and music on separate tracks. For a recording with baked-in music, select the recording and open `Audio > Basic > Isolate voice` (**Vocal isolation** in some builds) and choose **Keep vocal**. Bypass isolation if consonants break up.
2. Enable **Normalize loudness** on the dialogue clips before balancing the music. Listen across a cut between takes and trim any remaining jump with **Volume**.

![Process only the dialogue and automate the separate music bed](./assets/tracks.svg)

3. On the separate music clip use the diamond beside `Basic > Volume`. At **0.2 s before** speech, set **−6 dB**. At the first word, set **−18 dB**. These are example clip gains, a **12 dB** drop.
4. Add a third point at **−18 dB** on the last syllable. Restore **−6 dB** about **0.4 s later**. For a pause shorter than the two ramps combined, keep the low level through the next line.

![Four volume keyframes around the spoken phrase](./assets/envelope.svg)
