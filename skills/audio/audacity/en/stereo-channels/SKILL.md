---
name: audacity-stereo-channels
title: "Stereo splits, panning and channel pairing"
description: "Choose hard-panned or centered splits and rebuild a stereo track in the intended channel order."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Split Stereo Track", "Split Stereo to Mono", "Make Stereo Track"]
sources:
  - title: "Audacity Manual · Splitting and Joining Stereo Tracks"
    url: "https://manual.audacityteam.org/man/splitting_and_joining_stereo_tracks.html"
  - title: "Audacity Manual · Tracks Menu: Mix"
    url: "https://manual.audacityteam.org/man/tracks_menu_mix.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Stereo splits, panning and channel pairing

A stereo split yields two editable tracks. Their pan positions determine how the pair sounds before recombination.

1. Open the track panel’s three-dot menu. `Split Stereo Track` places the upper channel fully left and the lower fully right.

2. `Split Stereo to Mono` centers both tracks. Each now feeds both output channels. Mute one to work with the other source alone.

3. Place the desired left source above the right source. Choose `Make Stereo Track` from the **upper** track’s menu to pair it with the next track.

![Split Stereo Track Hard left / right · Split Stereo to Mono Both centered · Make Stereo Track Top → L · Bottom → R](./assets/diagram.svg)

4. Pairing treats each input as 0 dB and assigns sides by order. Swap the two tracks before pairing to exchange channels.

5. To retain gain, pan and envelope contributions, select both tracks and use `Tracks > Mix > Mix and Render`. Centered mono sources can yield a mono mix.
