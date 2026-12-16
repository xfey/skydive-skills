---
name: fl-studio-edison-clean
title: "Edison noise profiles, trims and normalization"
description: "Learn a noise floor, monitor the removed signal and trim quiet edges before peak normalization."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Edison", "Denoise", "Trim side noise", "Normalize"]
sources:
  - title: "Image-Line · Edison - Menu buttons"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison_3.htm"
  - title: "Image-Line · Audio Editor - Noise Removal Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/editortool_clean.htm"
  - title: "Image-Line · Edison - Special controls"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison_5.htm"
---

# Edison noise profiles, trims and normalization

1. In Edison select a short stretch containing only constant background noise. Choose `Tools > Acquire noise profile` (**⌥U**, **Alt+U**).

2. Select the audio to clean and open `Tools > Clean up (denoise)` (**⌘U**, **Ctrl+U**). Enable Denoiser and Preview. Amount sets suppression in dB.

3. Switch on Output noise only to hear what will disappear. Reduce suppression if pitched details or consonants are audible there. Disable that monitor before accepting.

![Noise profile → Noise alone · Trim side noise → Keep central audio · Normalize → Peak at 0 dBFS](./assets/diagram.svg)

4. Drag vertically on the peak meter to set the gate threshold. `Tools > Trim side noise` removes quiet edges. A high threshold can shorten soft attacks and decays.

5. Select the intended range and choose Normalize (**⌘N**, **Ctrl+N**) to bring its highest peak to full scale. All remaining noise rises by the same gain.
