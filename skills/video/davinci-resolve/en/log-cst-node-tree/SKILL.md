---
name: davinci-resolve-log-cst-node-tree
title: "Dual CST grading from Sony S-Log3 through DWG to Rec.709"
description: "Transform camera Log into DaVinci Wide Gamut, grade there and map the result to Rec.709 Gamma 2.4."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [CST, S-Log3, DaVinci Wide Gamut, color management, Rec.709]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 9 · Color Management"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Darren Mostyn · Color Space Transform"
    url: "https://www.youtube.com/watch?v=CtSBVKmHkjU"
---

# Dual CST grading from Sony S-Log3 through DWG to Rec.709

This recipe assumes **S-Gamut3.Cine / S-Log3** footage without a baked-in LUT. Check the gamut in the camera report. S-Gamut3 uses a different matrix.

1. Press **Shift+9** → `Color Management`. Choose `Color science > DaVinci YRGB`, `Timeline color space > DaVinci WG/Intermediate` and **Rec.709 Gamma 2.4** for output. In this mode the nodes perform the conversions.
2. On `Color` (**Shift+6**), press **Option+S** (Windows **Alt+S**) three times. Label nodes **IN**, **Balance**, **Look**, **OUT**. Drag `Effects > Color Space Transform` onto IN and OUT separately.

![Two CSTs enclose the balance and look nodes](./assets/tree.svg)

3. On IN, set `Input Color Space` to **Sony S-Gamut3.Cine** and `Input Gamma` to **Sony S-Log3**. Output **DaVinci Wide Gamut / DaVinci Intermediate**. Set both tone and gamut mapping to `None`.
4. On OUT, enter that same wide-gamut pair as input. Choose **Rec.709 / Gamma 2.4** as output, `Tone Mapping Method > DaVinci` and `Gamut Mapping Method > Saturation Compression`.
5. With OUT active, adjust `Offset` and `Temp` on Balance, then contrast on Look. If highlights flatten, lower exposure **before** OUT while watching `Scopes > Waveform`. Remove any additional camera-to-709 LUT.

![Gamut and gamma pairs for Sony Log, wide gamut and SDR](./assets/pairs.svg)
