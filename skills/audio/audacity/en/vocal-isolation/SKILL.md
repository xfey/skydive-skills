---
name: audacity-vocal-isolation
title: "Optional vocal reduction and center isolation"
description: "Use the downloadable Nyquist effect to separate shared stereo content within a frequency band."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Vocal Reduction and Isolation", "Nyquist Plugin Installer", "Stereo"]
sources:
  - title: "Audacity Manual · Vocal Reduction and Isolation"
    url: "https://manual.audacityteam.org/man/vocal_reduction_and_isolation.html"
  - title: "Audacity Manual · Nyquist Plugin Installer"
    url: "https://manual.audacityteam.org/man/nyquist_plug_in_installer.html"
  - title: "Audacity Manual · Plugin Manager - Add / Remove Effects, Generators and Analyzers"
    url: "https://manual.audacityteam.org/man/manage_effects_generators_and_analyzers.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Optional vocal reduction and center isolation

Audacity stopped bundling `Vocal Reduction and Isolation` in 3.5. The plug-in distinguishes channel position and frequency, so other centered instruments can also be affected.

1. Download the Nyquist .ny file linked from the manual. Use `Tools > Nyquist Plugin Installer`, restart Audacity and check `Effect > Plugin Manager`.

2. Select a stereo passage and open `Effect > Special > Vocal Reduction and Isolation` with default effect grouping. The optional plug-in can display controls in English.

3. Run its correlation analysis first. Identical channels collapse under subtraction. A hard-panned or widely reverberant voice has little shared center to remove.

![Stereo input L · C · R · Center removed Side content · Center isolated Dual mono](./assets/diagram.svg)

4. Choose stereo vocal removal to preserve side material or isolation for a dual-mono center result. Narrow the lower and upper cutoffs to spare bass and cymbals.

5. Increase separation strength gradually. Compare a short preview for lost center instruments and residual side reflections before processing the whole range.
