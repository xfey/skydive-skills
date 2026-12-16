---
name: gimp-color-balance
title: "Color Balance and temperature correction"
description: "Separate a global illuminant shift from color casts tied to brightness."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Color Balance", "Color Temperature", "Preserve luminosity", "Cast", "Color"]
sources:
  - title: "GIMP 3.0 — Color Balance"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-color-balance.html"
  - title: "GIMP 3.0 — Color Temperature"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-color-temperature.html"
---

# Color Balance and temperature correction

Color Temperature relates two white points. Color Balance adjusts opposing colors within overlapping tonal ranges.

`Colors > Color Balance`

1. For a global cast first compare `Colors > Color Temperature`. Set original and intended temperatures in kelvin and inspect neutral areas.
2. In Color Balance choose Shadows, Midtones or Highlights. Begin with the range where the cast is strongest.
3. Move the opposing sliders toward cyan to reduce red, magenta to reduce green or yellow to reduce blue.

![Warm cast · Opposing pairs · Cool cast](./assets/diagram.svg)

4. Toggle **Preserve luminosity** to compare tonal changes. Use small corrections and recheck neighboring ranges.
5. Reset only the active range to judge its contribution. Use sample points on neutral tones at different brightness levels.
