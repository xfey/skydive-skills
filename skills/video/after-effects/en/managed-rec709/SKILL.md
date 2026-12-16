---
name: after-effects-managed-rec709
title: "Adobe color management for sRGB and Rec. 709"
description: "Set input interpretation, working space, monitor preview and delivery profiles independently."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["color management", "Rec. 709", "sRGB", "Output Color Space"]
sources:
  - title: "Managing color in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/adjust-colors/color-management/color-management.html"
  - title: "Basics of rendering and exporting in After Effects CC"
    url: "https://helpx.adobe.com/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
---

# Adobe color management for sRGB and Rec. 709

For an SDR video master with web graphics, specify what the pixels mean at import and where they should land on export.

1. In `File > Project Settings > Color` use **Adobe color managed** for the color engine. Set **Working Color Space** to the delivery profile, for example **Rec.709 Gamma 2.4**.

2. Select an untagged graphic in **Project**, choose `File > Interpret Footage > Main > Color`. If its source is known to be sRGB, set **Override Media Color Space** to **sRGB IEC61966-2.1**.

![Color management · Tagged input · Working space · Delivery](./assets/diagram.svg)

3. Keep correctly tagged footage at its detected input space. Leave **Preserve RGB** off on color artwork so its values convert into the working space.

4. Activate the viewer and enable `View > Use Display Color Management`. This preview transform uses the monitor profile. It does not bake that profile into the movie.

5. In **Render Queue** open the **Output Module** link, then **Color**. Set **Output Color Space** to the requested Rec. 709 profile. Avoid a second conversion LUT on an adjustment layer.
