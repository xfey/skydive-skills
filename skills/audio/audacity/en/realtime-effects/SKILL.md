---
name: audacity-realtime-effects
title: "Real-time stacks, master effects and rendering"
description: "Route track processing into the master mix, bypass stages and choose when to write effects to audio."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Realtime Effects", "Master Effects", "VST3", "AU", "LV2"]
sources:
  - title: "Audacity Manual · Track Control Panel and Vertical Scale"
    url: "https://manual.audacityteam.org/man/track_control_panel_and_vertical_scale.html"
  - title: "Audacity Manual · Effect Menu"
    url: "https://manual.audacityteam.org/man/effect_menu.html"
  - title: "Audacity Support · Using master effects & realtime effects"
    url: "https://support.audacityteam.org/audio-editing/using-realtime-effects"
  - title: "Audacity Manual · Tracks Menu: Mix"
    url: "https://manual.audacityteam.org/man/tracks_menu_mix.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Real-time stacks, master effects and rendering

A real-time insert processes the entire track during playback and export. A menu effect writes the selected audio when applied.

1. Click `Effects` in the track panel, then `Add effect`. Choose a compatible built-in effect, VST3 or LV2 plug-in. macOS also supports Audio Units (AU).

2. Click the effect name to edit during playback. Drag rows to change the top-to-bottom order. EQ before compression changes what drives the compressor.

3. Use power buttons to bypass one stage or the stack. Choose `No Effect` from a row’s arrow to remove that stage.

![Track inserts EQ → compression · Master Effects Sum → limiter · Menu processing Selection rewritten](./assets/diagram.svg)

4. In 3.6 and later, `Master Effects` below the track stack acts on the combined mix. A master limiter sees summed peaks across tracks.

5. For a local edit select a range and choose a processor under `Effect`, then `Apply`. To print track inserts instead, select the track and use `Tracks > Mix > Mix and Render`.
