---
name: premiere-pro-music-auto-ducking
title: "Duck music under dialogue and bridge short pauses"
description: "Generate music volume keyframes from speech, then flatten unwanted rises between phrases."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Essential Sound", "ducking", "voiceover", "volume keyframes"]
sources:
  - title: "Automatically duck audio in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/automatically-duck-audio.html"
  - title: "Edit audio with Essential Sound panel in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/audio-editing-with-essential-sound-panel.html"
  - title: "How to Mix Sound in Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2021/11/12/how-to-mix-sound-for-video-in-premiere-pro"
---

# Duck music under dialogue and bridge short pauses

Keep the music up in the intro, lower it before the first word and bring it back after the last line.

1. Open **Window > Essential Sound**. Tag the voice clips **Dialogue** and the bed **Music**. Select only the music and expand **Ducking**.
2. Under **Duck Against** choose the dialogue icon alone. Start with **Duck Amount −12 dB** and **Fade Duration 600 ms**. For fast cuts try 250 ms.

![Leave room for the first word](./assets/duck.svg)

3. Set **Fade Position** outside dialogue to reach the lower level before speech. Adjust **Sensitivity** while listening for missed quiet words. Keep **Auto-update keyframes** on while recutting if available.
4. For manual control disable automatic updates and click **Generate Keyframes**. Expand the music track to see the four volume points around each phrase.
5. If the bed jumps up during a 300 ms breath, select the high points inside that gap and press **Delete**. Leave the two low points level. Regeneration replaces manual edits.

![Hold the lower level across a breath](./assets/breath.svg)
