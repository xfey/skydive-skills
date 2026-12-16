---
name: after-effects-shared-track-mattes
title: "Reveal two clips with one Alpha or Luma track matte"
description: "Route one animated matte to two footage layers and invert one side for a complementary reveal."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [Track Matte, Alpha Matte, Luma Matte, invert, transition]
sources:
  - title: "Track Mattes and Traveling Mattes"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-transparency-and-compositing/work-with-track-mattes-and-traveling-mattes/track-mattes-and-traveling-mattes.html"
  - title: "School of Motion • How To Use Track Mattes in After Effects"
    url: "https://schoolofmotion.com/blog/how-to-use-track-mattes-in-after-effects"
---

# Reveal two clips with one Alpha or Luma track matte

Use opaque type over transparency to cut clip A into the letters. Use a black-to-white texture for a wipe driven by brightness.

1. Stack **Title**, **A**, **B** in the Timeline. Press **F4** to show **Modes**, or right-click a column header and choose `Columns > Modes`.
2. In **A’s Track Matte** column, drag the pick whip to **Title** or select it from the list. Choose **Alpha Matte**. Leave Title’s video switch off. Its alpha still controls A.
3. On **B**, choose the same source and toggle **Invert** for **Alpha Inverted Matte**. The source can sit anywhere in the stack. Animate Title’s **Scale (S)** to move both boundaries together.

![One hidden title drives normal and inverted mattes on two layers](./assets/routing.svg)

4. For a texture wipe, assign the same full-frame grayscale layer to both clips. Switch both **Alpha/Luma** controls to **Luma** and keep B inverted. White reveals A, black reveals B. An opaque black layer passes all of A in Alpha mode.

![Alpha ignores black ink while Luma reads brightness](./assets/channels.svg)

5. For soft edges over an opaque background clip, clear B’s matte and leave B fully visible below A. Two opposite 50% mattes stacked in Normal mode yield only **75%** combined opacity.
