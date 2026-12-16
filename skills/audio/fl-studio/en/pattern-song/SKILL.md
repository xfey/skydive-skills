---
name: fl-studio-pattern-song
title: "Pattern and Song playback"
description: "Switch transport scope, find empty patterns and distinguish shared notes from channel settings."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Pattern Mode", "Song Mode", "Clone"]
sources:
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
  - title: "Image-Line · Patterns menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_patterns.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# Pattern and Song playback

1. Click PAT / SONG beside Play or press **L**. PAT loops the pattern in the toolbar selector. SONG follows the Playlist playhead and its time selection.

2. Open the Channel Rack with **F6**. Changing the pattern switches all rows of steps, Piano Roll scores and associated events together.

3. Use `Patterns > Find next empty` (**F4**) to name a fresh pattern. The instruments and their Mixer assignments remain available.

![PAT → Loop current score · SONG → Clips on timeline · Clone → Independent notes](./assets/diagram.svg)

4. Open Playlist (**F5**), pick a pattern in the Picker Panel and click with Draw (**P**). Repeated placements reference the same pattern.

5. Use `Patterns > Clone` (**⇧⌘C** on Mac, **Ctrl+Shift+C** on Windows) to vary the score. A change to the shared generator preset still affects both patterns.

6. If letter keys play notes, turn off `Typing keyboard to piano keyboard` with **⌘T** (**Ctrl+T**). Space starts or stops playback. **⌘Space** (**Ctrl+Space**) pauses if the OS passes that shortcut through.
