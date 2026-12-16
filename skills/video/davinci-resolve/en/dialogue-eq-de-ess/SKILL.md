---
name: davinci-resolve-dialogue-eq-de-ess
title: "Fairlight channel EQ and narrow-band De-Esser"
description: "Sweep a narrow EQ band for room resonance and target sharp S sounds with Fairlight FX De-Esser."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Fairlight, dialogue EQ, De-Esser, resonance]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Fairlight Audio Post"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fairlight-Audio-Post.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 181 · Fairlight FX"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "影视飓风 · 达芬奇音频教程，均衡器"
    url: "https://www.youtube.com/watch?v=ABMOxmjreGI"
---

# Fairlight channel EQ and narrow-band De-Esser

Track EQ changes the spectrum throughout the track. A clip De-Esser attenuates the selected band as sibilance triggers it. Higher Q narrows a bell filter.

1. On `Fairlight` (**Shift+7**) loop a phrase with vowels and S sounds. Double-click the track’s `EQ` graph in `Mixer`. Set Band 1 to high-pass and start at **70 Hz**. Back off if vowels thin out.
2. Select a bell on Band 3. Set **Q 5**, temporarily boost **6 dB** and sweep **200–500 Hz** for the hollow ring. At the worst frequency replace the boost with a **2–4 dB cut**. Compare with EQ bypassed.

![A temporary search boost becomes a small resonance cut](./assets/eq.svg)

3. Drag `Effects > Fairlight FX > De-Esser` onto the clip. Set `Range` to `Narrow Band`. Enable `Listen to Ess Only` and sweep `Target Frequency` through **5–8 kHz** until removed audio is mostly hiss.
4. Turn off Listen. Start with `Reaction Time > Medium`. Increase `Amount` until sharp peaks soften. If consonants disappear or speech lisps, lower Amount and narrow the affected range.

![Narrow-band attenuation acts on short bursts of sibilance](./assets/ess.svg)
