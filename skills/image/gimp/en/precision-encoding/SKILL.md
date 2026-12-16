---
name: gimp-precision-encoding
title: "Bit depth, floating point and channel encoding"
description: "Choose storage precision separately from linear or perceptual tone spacing."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Encoding", "Bit depth", "Floating point", "Linear light", "Perceptual"]
sources:
  - title: "GIMP 3.0 — “Encoding” Submenu"
    url: "https://docs.gimp.org/3.0/en/gimp-image-encoding.html"
  - title: "GIMP 3.0 — “Mode” Submenu"
    url: "https://docs.gimp.org/3.0/en/gimp-image-mode.html"
---

# Bit depth, floating point and channel encoding

GIMP 3.0 calls this submenu Encoding. In 2.10 look for `Image > Precision`. These settings affect the entire image.

`Image > Encoding`

1. Use RGB or grayscale. Integer channels offer 8, 16 or 32 bits. Eight bits give 256 codes per channel, often enough for final delivery.
2. Choose **16-bit floating point** for moderate memory use or **32-bit floating point** for repeated calculations and values outside 0–1.
3. Linear light represents equal energy steps. Non-Linear follows the profile response. Perceptual (sRGB) uses the sRGB transfer curve where offered.

![8-bit steps · Float range · Tone response](./assets/diagram.svg)

4. Avoid 8-bit linear storage for smooth shadows. Too few dark codes produce visible bands. Converting an existing 8-bit source cannot restore lost steps.
5. Reduce precision on an output copy. Compare dithering on smooth gradients and keep the high-precision XCF.
