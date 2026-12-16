---
name: affinity-designer-icc-profiles
title: "Assigning, converting and embedding ICC profiles"
description: "Choose whether to preserve color values or translate them into a destination space."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Assign", "Convert", "Embed ICC profile", "Color Profile"]
sources:
  - title: "Affinity Designer 2 · Color management"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Clr/ClrProfiles.html"
  - title: "Affinity Designer 2 · Document setup"
    url: "https://affinity.help/designer2/en-US.lproj/pages/GetStarted/DocumentSetup.html"
  - title: "Affinity Designer 2 · Export Settings"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/exportSettings.html"
---

# Assigning, converting and embedding ICC profiles

Choose whether to preserve color values or translate them into a destination space.

1. For defaults open **Affinity Designer > Settings > Color** (**Edit > Settings > Color** on Windows). Opened files normally retain their profiles. **Convert opened files to working space** changes this behavior.

2. For the active document use **File > Document Setup > Color**. Choose the destination **Color Profile**. **Assign** leaves the numbers intact and changes how they are interpreted, useful for correcting an incorrect tag.

![Assigning, converting and embedding ICC profiles · Assign · Convert · Embed ICC profile](./assets/controls.svg)

3. **Convert** recalculates values to preserve appearance where possible. A narrower gamut can discard differences permanently. Preview the destination with a Soft Proof adjustment before conversion.

4. In **File > Export > Advanced**, choose **ICC profile** and **Embed ICC profile** for supported raster formats. For PDF use **Profile** and **Embed profiles** so readers can interpret the color data.
