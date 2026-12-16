---
name: davinci-resolve-voice-sidechain-ducking
title: "Fairlight sidechain ducking and −14 LUFS integrated loudness"
description: "Learn room noise, drive music compression from dialogue and measure the complete mix in Fairlight."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Fairlight, sidechain, noise reduction, LUFS, ducking]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Fairlight Audio Post"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fairlight-Audio-Post.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 177, 182 · Dynamics and Audio Meters"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Casey Faris · Background music levels"
    url: "https://www.youtube.com/watch?v=49olrme1dcc"
---

# Fairlight sidechain ducking and −14 LUFS integrated loudness

Dialogue on **A1** drives the detector of the music compressor on **A2**. Gain reduction affects A2 alone. **−14 LUFS integrated** and **≤ −1 dBTP** are example web targets.

1. Open `Fairlight` (**Shift+7**). Drag `Effects > Fairlight FX > Noise Reduction` onto the dialogue clip. In `Manual` mode turn on `Learn`, play room tone alone and turn Learn off before speech begins.
2. In `Mixer` double-click A2’s `Dynamics` graph. Enable `Compressor`. Under `Sidechain` choose `Source > A1` and enable `On`. Toggle `Listen` briefly to confirm speech reaches the detector.

![A1 drives the A2 compressor while both tracks reach the mix](./assets/route.svg)

3. Try **4:1**, `Attack` **10 ms**, `Hold` **120 ms**, `Release` **350 ms**. Lower `Threshold` until words produce **4–8 dB** of gain reduction. Lengthen Hold if the bed swells between syllables.
4. In the main mix `Loudness` meter menu select `BS.1770-4` and `Absolute Scale`. Click `Reset`, then `Start` and play the entire program once. Read `Integrated` and `True Peak`.
5. For **−16 LUFS / −4 dBTP**, raise the main bus **2 dB**, reset and remeasure. If peaks would exceed the ceiling, trim the loudest transients first.

![Hold bridges short pauses before the music returns](./assets/duck.svg)
