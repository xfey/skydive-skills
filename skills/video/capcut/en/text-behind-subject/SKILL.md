---
name: capcut-text-behind-subject
title: "Text behind a subject with Auto removal"
description: "Composite text between the source and an aligned foreground cutout, then animate the text inside a compound clip."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [text behind subject, Auto removal, compound clip, title, depth]
sources:
  - title: "How to Put Text Behind a Person in CapCut 2026: The Viral Depth Effect"
    url: "https://www.capcut.com/resource/how-to-put-text-behind-a-person-in-capcut"
  - title: "How To Add Text Behind Object In CapCut PC · CapCut PC"
    url: "https://www.youtube.com/watch?v=KTilsaiMook"
  - title: "文字在人物背后效果，只需3步 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1S24y1F7Ej/"
---

# Text behind a subject with Auto removal

The upper cutout hides only the overlapping part of the text. Match source timing, crop and transform between the two video layers.

1. Select the trimmed shot. **Option-drag** (Windows **Alt-drag**) a copy straight up, snap both starts together and mute the upper copy. Leave room between the clips for a text track.
2. Use `Text > Add text` and position the title across the foreground boundary. Select only the title and lower video, then right-click **Create compound clip**. Leave the foreground copy above it.

![The title and original shot sit inside the lower compound](./assets/stack.svg)

3. Select the upper copy and enable `Video > Remove BG > Auto removal`. A double outline during movement usually means the copies differ in timing, crop or scale.
4. Double-click the compound. Set two **Position** keys on the text, for example **12 frames** apart, and change X to move it behind the cutout. Return to the main timeline to view the composite.

![Title travel inside the compound while both video copies stay aligned](./assets/travel.svg)

![Title above the source compared with title below the cutout](./assets/before-after.png)
