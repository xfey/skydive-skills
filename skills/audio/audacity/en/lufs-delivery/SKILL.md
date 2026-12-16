---
name: audacity-lufs-delivery
title: "Program loudness and peak-limited delivery"
description: "Target a specified integrated LUFS level on a rendered mix and account for peaks introduced by the gain change."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["LUFS", "Loudness Normalization", "Limiter", "EBU R128"]
sources:
  - title: "Audacity Manual · Mixing Audio Tracks"
    url: "https://manual.audacityteam.org/man/mixing.html"
  - title: "Audacity Manual · Loudness Normalization"
    url: "https://manual.audacityteam.org/man/loudness_normalization.html"
  - title: "Audacity Manual · Limiter"
    url: "https://manual.audacityteam.org/man/limiter.html"
  - title: "Audacity Manual · Perceived Loudness (EBU R 128)"
    url: "https://manual.audacityteam.org/man/perceived_loudness_ebu_r_128.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Program loudness and peak-limited delivery

Apply the target to the final channel layout. Normalizing separate tracks cannot predict their summed loudness.

1. Choose `Tracks > Mix > Mix and Render to New Track` and mute the originals. Select only the full mix including intended fades. Avoid applying master processing twice.

2. Under `Effect > Volume and Compression > Loudness Normalization` choose `perceived loudness`. Enter the delivery specification, for example −23 LUFS for EBU R128 or −16 LUFS for a stereo podcast target.

3. A shift from −20 to −16 LUFS needs roughly +4 dB. A −2 dBFS peak could reach +2 dBFS. Keep the intermediate mix in 32-bit float.

![Source mix −20 LUFS · Loudness gain +4 dB · Peak limiting −1 dBFS ceiling](./assets/diagram.svg)

4. In the same group open `Limiter`. For an example −1 dBFS sample ceiling set `Threshold (dB)` and `Make-up target (dB)` both to −1 to avoid extra make-up.

5. Limiting changes integrated loudness. Measure the final output with a LUFS meter and adjust upstream gain if necessary. A dBTP specification also needs a true-peak meter after encoding.
