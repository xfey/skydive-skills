---
name: audition-spot-healing
title: "Spot Healing Brush and Auto Heal"
description: "Replace isolated spectral defects with surrounding audio while preserving adjacent frequencies."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Spot Healing Brush", "Auto Heal", "Spectral Frequency Display"]
sources:
  - title: "Selecting audio & audio ranges in Adobe audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/selecting-audio.html"
  - title: "Applying noise reduction techniques and restoration effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
---

# Spot Healing Brush and Auto Heal

A short broadband click often appears as a vertical streak across sustained horizontal bands.

1. In **Waveform**, press **⇧D** (Shift+D). Right-drag the time ruler around the streak, then press **B** for **Spot Healing Brush**.

2. Set brush **Size** just wider than the defect. Paint along the streak. A broad horizontal stroke also catches audio before and after it.

![Click · Vertical streak · Spot Healing Brush · Cover the defect · Auto Heal · Adjacent detail retained](./assets/diagram.svg)

3. Click and hold or drag to heal. A quick click normally places the playhead. **Create Circular Selection On Mouse Down** in General preferences changes this behavior.

4. For a shaped repair, use **Lasso Selection**, subtract unwanted areas with **Option**-drag (Alt-drag), then run `Favorites > Auto Heal`.

5. **Auto Heal** accepts selections up to four seconds. For a longer recurring sound, model an isolated occurrence in **Sound Remover**.
