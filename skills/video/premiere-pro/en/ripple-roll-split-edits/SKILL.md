---
name: premiere-pro-ripple-roll-split-edits
title: "Ripple and Rolling Edits: Sync Lock, J-Cuts and L-Cuts"
description: "Trim one edge with downstream movement or roll a shared boundary to offset sound and picture."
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

# Ripple and Rolling Edits: Sync Lock, J-Cuts and L-Cuts

Ripple changes the duration of one clip. A roll trades frames between adjacent clips and preserves their combined duration.

1. Enable **Sync Lock** on tracks that should follow ripple edits. **Linked Selection** controls selection of linked audio and video. Lock tracks that must stay fixed.

2. Use **Ripple Edit** (**B**) and drag one edge to shift following material by the trim amount. With **Rolling Edit** (**N**), drag the shared edit to extend one side and shorten the other.

![Same trim, different running time](./assets/ripple-roll.svg)

3. For a **J-cut**, hold **Option** (Windows **Alt**) with **N** active and drag only the audio edit left. Incoming audio begins before the picture changes.

4. For an **L-cut**, roll only the audio edit right from an aligned cut. Outgoing audio continues after the picture changes.

5. If a roll stops early, inspect the head of the incoming source for a J-cut or the outgoing tail for an L-cut. The extended side needs unused recorded audio.

![Dialogue leads or trails the picture](./assets/split.svg)
