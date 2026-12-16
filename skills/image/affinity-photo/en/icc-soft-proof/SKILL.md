---
name: affinity-photo-icc-soft-proof
title: "ICC conversion and CMYK soft proofing"
description: "Simulate a print profile, identify out-of-gamut colors and keep the proof simulation out of the final file."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["ICC", "CMYK", "Rendering Intent", "Soft Proof", "Gamut check", "Export"]
sources:
  - title: "Affinity Photo 2 · Color management"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Clr/ClrProfiles.html"
  - title: "Affinity Photo 2 · Soft Proof adjustment"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Adjustments/adjustment_softProof.html"
---

# ICC conversion and CMYK soft proofing

Simulate a print profile, identify out-of-gamut colors and keep the proof simulation out of the final file.

1. Place **Layers > Adjustments > Soft Proof** above the artwork. Choose the press and paper ICC profile as **Proof Profile**. Correct colors on layers below this simulation.

2. Compare **Perceptual** for preserving color relationships with **Relative colorimetric** for in-gamut accuracy. **Black point compensation** maps shadow contrast to the proof profile.

![ICC conversion and CMYK soft proofing · Soft Proof · Gamut check · Export](./assets/controls.svg)

3. **Gamut check** marks RGB colors with no CMYK equivalent in gray. Disable the check and hide the entire proof layer before export or print, since visible adjustments render into output.

4. For actual conversion use **Document > Convert Format / ICC Profile** and select CMYK with the destination profile. In **File > Export**, enable **Embed ICC profile** for supported formats.
