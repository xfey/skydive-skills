---
name: premiere-pro-ripple-roll-split-edits
title: "Tighten dialogue with ripple trims and J and L cuts"
description: "Remove dead time with sync locks, then move only the sound boundary to lead or trail picture."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["ripple", "rolling edit", "J-cut", "L-cut", "sync lock"]
sources:
  - title: "Perform ripple edits in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-ripple-edits.html"
  - title: "Perform rolling edits in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-rolling-edits.html"
  - title: "Create J and L cuts in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-j-cuts-and-l-cuts.html"
  - title: "Use sync lock to prevent changes in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-sequence/sync-lock-to-prevent-changes.html"
  - title: "PR2022剪辑与包装教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1020"
---

# Tighten dialogue with ripple trims and J and L cuts

Two linked dialogue shots meet on V1 and A1. First change the running time, then set the handoff between speakers.

1. Enable **Sync Lock** on tracks that must follow the cut. Keep **Linked Selection** on. Press **B** for **Ripple Edit** and pull the outgoing tail left 10 frames to remove silence.
2. The second shot moves up 10 frames. For a fixed total duration use **Rolling Edit** (**N**) across the shared cut instead. Both edges change by equal and opposite amounts.

![Same trim, different running time](./assets/ripple-roll.svg)

3. For a **J-cut**, hold **Option** (Windows **Alt**) with **N** active and drag only the A1 cut 6 frames left. The reply starts under the listener’s face.
4. For an **L-cut**, start from aligned cuts and roll A1 right 8 frames. Let the previous speaker finish over the reaction shot.
5. If a roll stops early, inspect the head of the incoming source for a J-cut or the outgoing tail for an L-cut. The extended side needs unused recorded audio.

![Dialogue leads or trails the picture](./assets/split.svg)
