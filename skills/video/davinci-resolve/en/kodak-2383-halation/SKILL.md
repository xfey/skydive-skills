---
name: davinci-resolve-kodak-2383-halation
title: "Kodak 2383 D65 print LUT, Cineon transform and Halation"
description: "Feed the D65 print LUT a Cineon signal and tune warm highlight fringes separately in Resolve Studio."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Kodak 2383, film looks, Cineon, halation, LUT, Studio]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 9 · Color Management"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Cullen Kelly · Resolve Film LUTs"
    url: "https://www.youtube.com/watch?v=O6InkdLC1-g"
---

# Kodak 2383 D65 print LUT, Cineon transform and Halation

Start with a **Rec.709 Gamma 2.4** graded image in a DaVinci YRGB timeline set to the same space. This is a creative print simulation. Only the Halation effect requires Studio.

1. On `Color` (**Shift+6**), use **Option+S** (Windows **Alt+S**) to append **Cineon**, **Print** and **Halo** after the balance node. Keep exposure adjustments upstream.
2. Drag `Effects > Color Space Transform` onto Cineon. Set input **Rec.709 / Gamma 2.4**, output **Rec.709 / Cineon Film Log** and both mapping methods to `None`. The image should look flat here.

![Cineon feeds the print LUT, then a display-referred halation pass](./assets/print.svg)

3. Select Print. In `LUTs > Film Looks`, double-click `Rec709 Kodak 2383 D65`. This stage already returns display contrast. If the blacks plug up, lift shadows before Cineon. To compare, bypass **Cineon and Print together**.
4. On Halo, search `Effects` for `Halation`. Under `Dye Layer Reflections`, start at `Strength` **0.200** and `Saturation` **0.500**. Inspect a bright edge over dark tones at 100%.
5. Toggle Halo with **Cmd+D** (Windows **Ctrl+D**). Lower Strength if the glow spreads too far, or Saturation if thin edges turn solid red.

![Highlight cross section with a warm fringe on the dark side](./assets/fringe.svg)

![Illustrated night lights before and after the print treatment](./assets/night.png)
