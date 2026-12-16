---
name: premiere-pro-slip-slide-beat
title: "Slip an action onto a beat, then slide the whole shot"
description: "Change the source frames or the two neighboring edit points independently with four-frame feedback."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["slip", "slide", "beat", "trim", "handles"]
sources:
  - title: "Perform slip edits in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-slip-edits.html"
  - title: "Perform slide edits in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-slide-edits.html"
  - title: "Premiere keyboard shortcuts | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
  - title: "PR2022剪辑与包装教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1020"
---

# Slip an action onto a beat, then slide the whole shot

Three contiguous shots A, B and C sit over a locked music bed. The middle shot lasts 24 frames.

1. Mark the beat with **M** on the sequence. If B’s clap lands three frames late but its cuts are right, choose **Slip** (**Y**).
2. Drag B left until both source timecodes advance by 3 frames, e.g. 100–123 becomes 103–126. Watch B’s new first and last frames in **Program Monitor**.

![Slip changes the source window](./assets/slip.svg)

3. Release and check the clap against the marker. A and C should still touch B at the original two cuts. If the slip hits the source end, shorten B or use a longer take.
4. If the action and both end frames are right but B belongs later, choose **Slide** (**U**). Drag B right four frames, watching A’s new Out and C’s new In.
5. For single-frame moves use **Option+.** (Windows **Alt+.**) to slide right or **Option+,** (Windows **Alt+,**) to slide left. Sliding right extends A and trims C.

![Slide trades frames between neighbors](./assets/slide.svg)
