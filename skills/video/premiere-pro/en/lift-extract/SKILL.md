---
name: premiere-pro-lift-extract
title: "Lift and Extract: Marked Ranges, Gaps and Ripple Removal"
description: "Remove a sequence range across targeted tracks while preserving time or closing the gap."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Lift", "Extract", "ripple delete", "track targeting"]
sources:
  - title: "Lift and paste frames in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-sequence/lift-and-paste-frames.html"
  - title: "Remove clips from sequences in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-sequence/remove-clips-from-a-sequence.html"
  - title: "Premiere keyboard shortcuts"
    url: "https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Lift and Extract: Marked Ranges, Gaps and Ripple Removal

Both commands put the marked material on the clipboard. Their difference is what happens to later edits.

1. Focus the timeline with **Shift+3**. Enable track targets for the material to remove. Mark the first and last included frames with **I** and **O**.

2. Use **Sequence > Lift** (**;**) to leave a gap. Downstream edits keep their timecodes. Unaffected lower tracks may show through.

3. Use **Sequence > Extract** (**'**) to close the interval. Check **Sync Lock** on companion tracks and track locks before shifting later material.

![Removing a marked middle range](./assets/controls.svg)

4. Place the playhead and use **Cmd+V** (Windows **Ctrl+V**) to paste the removed range. **Edit > Paste Insert** makes room for it.

5. Clear marks with **Option+X** (Windows **Ctrl+Shift+X**). For selected whole clips or a selected gap use **Edit > Ripple Delete** directly.
