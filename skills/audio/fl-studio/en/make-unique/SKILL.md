---
name: fl-studio-make-unique
title: "Make unique and sample copies"
description: "Choose independent clip settings, pattern notes or an independent audio file."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Make unique", "Make unique as sample", "Audio Clip"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
  - title: "Image-Line · Audio Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_audioclip.htm"
---

# Make unique and sample copies

1. In the Playlist (**F5**) click the icon at the upper left of a clip. Ordinary copies point to a shared pattern or Audio Clip Channel. Trimming an instance changes its audible window.

2. Choose `Make unique` on a Pattern Clip to create a separate score. Double-click that clip to edit its notes. The generators are still shared.

3. On an Audio Clip, `Make unique` creates another channel referencing the same file. Its stretching mode, pitch and Mixer target can now differ.

![Instances → Shared channel · Make unique → Shared file · Unique as sample → Separate files](./assets/diagram.svg)

4. Choose `Make unique as sample` to write a separate file. Select the new filename before editing or overwriting the waveform in a sample editor.

5. For multiple selected clips use `Playlist menu > Edit > Make unique` (**⇧⌘V**, **Ctrl+Shift+V**). For independent clip gain or fades, edit the instance handles directly.
