---
name: fl-studio-consolidate
title: "Consolidate selections or freeze tracks"
description: "Render Playlist material in place, preserve alignment and avoid printing effects twice."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Consolidate playlist selection", "Freeze", "Render"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
  - title: "Image-Line · Exporting Audio & MIDI"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/fformats_save_export.htm"
---

# Consolidate selections or freeze tracks

1. In the Playlist (**F5**) select Pattern and Audio Clips. Choose `Tools > Consolidate playlist selection > From selection start` (**⌥⌘C**, **Ctrl+Alt+C**) to print one Audio Clip.

2. Use **⇧⌥⌘C** (**Ctrl+Alt+Shift+C**) for From song start. The initial silence keeps files aligned when placed at bar one.

3. For separate freezes, right-click selected track headers > `Consolidate track(s)`. From track start begins each file at its first clip. Song start gives all rows a common origin.

![Selected clips → One render · Track start → First clip · Song start → Leading silence](./assets/diagram.svg)

4. In render settings include Insert effects to print the chain. Leave Master effects off when the result will play through the same Master. Leave remainder captures releases.

5. FL Studio mutes the source clips and normally routes the print to Master. Avoid routing a processed print through the same inserts again. Mute the print and unmute sources to revise.
