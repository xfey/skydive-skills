---
name: premiere-pro-dialogue-repair
title: "Clean interview noise without thinning consonants"
description: "Match dialogue clips, distinguish hum from broadband noise and reduce room tails selectively."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Essential Sound", "dialogue", "DeHum", "DeEss", "noise reduction"]
sources:
  - title: "Repair dialogue in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/repair-dialogue.html"
  - title: "Auto-match audio loudness in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/auto-match-audio-loudness.html"
  - title: "Edit audio with Essential Sound panel in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/audio-editing-with-essential-sound-panel.html"
  - title: "How to Mix Sound in Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2021/11/12/how-to-mix-sound-for-video-in-premiere-pro"
  - title: "How to Remove Audio Noise | Adobe Premiere Pro CC & Audition CC Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2018/3/17/how-to-remove-audio-noise-adobe-premiere-pro-cc-audition-cc-tutorial"
---

# Clean interview noise without thinning consonants

Use one line containing a quiet gap, a sustained vowel and a sharp S. Each exposes a different repair artifact.

1. Select takes from the same mic and room. In **Window > Essential Sound** tag **Dialogue** and use **Loudness > Auto-Match** to even out takes.
2. Under **Repair**, try **DeHum** at 50 Hz for mains buzz in China or 60 Hz where appropriate. For low handling thumps try **Reduce Rumble** instead.

![Identify the sound before repair](./assets/repair.svg)

3. For steady hiss start **Reduce Noise** around **2/10**. Increase while looping the gap, then back off when the vowel starts to sound watery.
4. For a reflective room add **Reduce Reverb** around **1–2/10**. Use **DeEss** only on clips with piercing S sounds. Bypass each repair individually at similar volume.
5. Split an unusually noisy sentence at breath gaps with **Cmd+K** (Windows **Ctrl+K**) and adjust that section separately. Measure delivery loudness on the final mix.

![Shorten the room tail after speech](./assets/room-tail.svg)
