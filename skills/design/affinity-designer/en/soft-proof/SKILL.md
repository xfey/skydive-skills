---
name: affinity-designer-soft-proof
title: "Soft proofing and gamut warnings"
description: "Preview a print profile, compare rendering intents and identify out-of-gamut colors."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Proof Profile", "Gamut check", "Proof hidden", "Soft Proof"]
sources:
  - title: "Affinity Designer 2 · Soft Proof adjustment"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Adjustments/adjustment_softProof.html"
  - title: "Affinity Designer 2 · Color management"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Clr/ClrProfiles.html"
  - title: "Affinity Designer 2 · Applying adjustments"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Adjustments/adjustment_applying.html"
---

# Soft proofing and gamut warnings

Preview a print profile, compare rendering intents and identify out-of-gamut colors.

1. Choose **Layer > New Adjustment > Soft Proof**. Place the adjustment above all content to preview. Set **Proof Profile** to the intended printer and paper profile. The document profile stays unchanged.

2. Under **Rendering Intent**, compare **Perceptual** for color relationships with **Relative colorimetric** for mapping between source and destination whites. Use **Absolute colorimetric** to simulate the source white point.

![Soft proofing and gamut warnings · Proof Profile · Gamut check · Proof hidden](./assets/controls.svg)

3. Toggle **Black point compensation** to compare dark detail. Enable **Gamut check** to show RGB colors lacking a CMYK equivalent in gray. Adjust affected colors below the proof layer.

4. Turn off the gamut warning for normal simulation. Hide or remove the entire proof adjustment before printing or exporting. Leaving it visible includes the simulation in the delivered artwork.
