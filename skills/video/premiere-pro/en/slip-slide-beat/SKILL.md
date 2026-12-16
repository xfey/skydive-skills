---
name: premiere-pro-slip-slide-beat
title: "Slip and Slide: Source Ranges, Neighbor Trims and Frame Nudges"
description: "Read the four-frame preview and change either a clip’s source range or its position between adjacent edits."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["slip", "slide", "four-frame preview", "handles"]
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

# Slip and Slide: Source Ranges, Neighbor Trims and Frame Nudges

Both tools preserve the selected clip’s duration. Slip keeps timeline boundaries fixed. Slide keeps source frames fixed.

1. Choose **Slip** (**Y**) and drag the clip horizontally. Its source In and Out shift by the same number of frames, limited by available head and tail handles.

2. In **Program Monitor** compare the new first and last frames with the fixed neighboring frames. Moving from 100–123 to 103–126 advances the source range three frames.

![Slip changes the source window](./assets/slip.svg)

3. Slip the selection one frame with **Option+Cmd+← / →** (Windows **Alt+Ctrl+← / →**). Add **Shift** for five frames.

4. Choose **Slide** (**U**) and drag between contiguous neighbors. The preview now shows changes to the preceding Out and following In. The side being extended needs spare source frames.

5. For single-frame moves use **Option+.** (Windows **Alt+.**) to slide right or **Option+,** (Windows **Alt+,**) to slide left. Sliding right extends A and trims C.

![Slide trades frames between neighbors](./assets/slide.svg)
