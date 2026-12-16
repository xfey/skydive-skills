---
name: audition-match-loudness
title: "Match Loudness batch targets and true peak limits"
description: "Scan files, choose an integrated loudness target and constrain true peaks during normalization."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Match Loudness", "ITU-R BS.1770-3", "EBU R128", "LUFS"]
sources:
  - title: "Adjusting loudness to match across the file | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/match-loudness.html"
  - title: "Match, fade, & mix clip volume with Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/clip-volume-matching-fading-mixing.html"
  - title: "How to use special effects with Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/special-effects.html"
---

# Match Loudness batch targets and true peak limits

The target describes the program average. A separate ceiling limits reconstructed peaks. Both can constrain the attainable gain.

1. Drop files into `Window > Match Loudness` and click **Scan**. Expand **Match Loudness Settings** and choose **Match To**.

2. **ITU-R BS.1770-3** specifies measurement. Use the delivery target and tolerance. **EBU R128** normally targets −23 LUFS. A file at −27 LUFS needs approximately +4 dB before limiting.

![Scan · Integrated LUFS · EBU R128 · Target −23 LUFS · True peak limiter · Example −1 dBTP](./assets/diagram.svg)

3. **Perceived Loudness** weights frequencies by hearing sensitivity. **Peak** aligns maxima and leaves average levels variable. In Multitrack reach these alternatives via `Clip > Match Clip Volume`.

4. Enable **True Peak Limiting** and set **Maximum True Peak Level** in dBTP. A −3 dBTP peak plus 4 dB would exceed a −1 dBTP ceiling by 2 dB.

5. Choose export settings for separate files and click **Run**. Rescan the outputs against tolerance because limiting can change integrated loudness.
