---
name: premiere-pro-music-auto-ducking
title: "Essential Sound Ducking: Triggers, Fades and Volume Keyframes"
description: "Generate music or ambience automation from tagged clips and refine the resulting volume envelope."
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

# Essential Sound Ducking: Triggers, Fades and Volume Keyframes

Ducking writes clip volume changes on the background audio. Moving a trigger clip can regenerate that curve.

1. Tag clips in **Window > Essential Sound**. Select **Music** or **Ambience** clips and enable **Ducking**. Under **Duck Against** choose the triggering types, such as **Dialogue**.

2. **Sensitivity** controls triggering. **Duck Amount** sets attenuation in dB and **Fade Duration** sets ramp length. For example, −12 dB over 600 ms gives a slower transition than over 250 ms.

![Leave room for the first word](./assets/duck.svg)

3. **Fade Position** places ramps outside, inside or across the trigger edges. Enable **Auto-update keyframes** to follow trims and moves.

4. For manual editing turn off automatic updates and click **Generate Keyframes**. Expand the audio track > **Show Keyframes > Clip Keyframes > Volume > Level** to see the ramps.

5. Select and delete the high points in a short gap to hold the reduced level. Regenerating overwrites manual changes.

![Hold the lower level across a breath](./assets/breath.svg)
