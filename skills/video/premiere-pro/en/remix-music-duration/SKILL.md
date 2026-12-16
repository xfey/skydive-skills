---
name: premiere-pro-remix-music-duration
title: "Remix Tool: Target Duration, Segments and Variations"
description: "Rearrange music at beat-aligned joins and control edit density and melodic or harmonic matching."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Remix", "music", "segments", "variations", "duration"]
sources:
  - title: "Remix audio in Premiere using AI | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/remix-audio-in-premiere.html"
  - title: "Remix in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/remix-in-premiere.html"
---

# Remix Tool: Target Duration, Segments and Variations

Remix analyzes beats and crossfades compatible sections at the original tempo. It prioritizes the beginning and ending of the clip.

1. In **Window > Essential Sound** tag the selected clip as **Music**. Enable **Duration > Remix** and enter **Target Duration**.

2. Alternatively, hold the **Ripple Edit Tool** in the toolbar and choose **Remix Tool**. Drag a clip edge to shorten or extend the music. Zigzag lines mark generated joins.

![Original and recombined musical sections](./assets/arrangement.svg)

3. Lower **Segments** for fewer cuts and longer continuous phrases. Raise it to allow more cuts and crossfades in complex arrangements.

4. **Variations** shifts matching toward melody or harmony. Play across each zigzag to catch lyric discontinuities since Remix treats voices as musical material.

5. Beat alignment typically lands within about a second of the target. For a fixed internal sync point, split there with **Cmd+K** (Windows **Ctrl+K**) and remix the sides independently.

![Edit density and alternative joins](./assets/joins.svg)
