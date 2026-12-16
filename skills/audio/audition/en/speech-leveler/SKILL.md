---
name: audition-speech-leveler
title: "Speech Volume Leveler and the noise floor"
description: "Balance quiet and loud phrases while limiting how much background the leveler lifts."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Speech Volume Leveler", "Target Dynamic Range", "Noise Gate"]
sources:
  - title: "Apply amplitude and compression effects to audio | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/amplitude-compression-effects.html"
  - title: "Understand editing audio and using essential sound panel | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/essential-sound-panel.html"
---

# Speech Volume Leveler and the noise floor

The leveler changes gain within a clip. A single loudness adjustment moves all phrases by the same amount.

1. Choose `Effects > Amplitude and Compression > Speech Volume Leveler`. Loop quiet speech with a pause. Start with low **Target Volume Level** and **Leveling Amount**.

2. Raise **Leveling Amount** until words rise above the background. If the pauses swell between phrases, reduce it.

![Input · Unequal phrases · Leveling Amount · Lift quieter speech · Noise Gate · Control low levels](./assets/diagram.svg)

3. Switch to a louder interval and set **Target Volume Level** relative to 0 dBFS. This control uses an amplitude reference, separate from integrated LUFS.

4. Try **Target Dynamic Range** between −45 and −60 dB. More negative values reduce background lift and weaken leveling of quiet words.

5. Use **Boost Low Signals** for brief soft syllables. With **Noise Gate** active, lower the threshold if the ends of words disappear.
