---
name: davinci-resolve-clip-speed-freeze
title: "Change Clip Speed, reverse playback and Freeze Frame"
description: "Control constant speed, ripple duration and choose between a whole-clip freeze and a bounded hold."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Change Clip Speed", "Ripple Sequence", "Freeze Frame", "reverse"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1071–1076"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1071"
---

# Change Clip Speed, reverse playback and Freeze Frame

For a fixed range at constant nonzero speed, **new duration = original duration × 100 ÷ absolute speed percentage**. At 200%, 96 timeline frames become 48.

1. On Edit (**Shift+4**), select the clip → `Clip > Change Clip Speed`. Enter Speed or Duration. `Reverse Speed` changes direction. `Pitch Correction` compensates attached audio for rate changes.

2. Enable `Ripple Sequence` to shift following edits by the duration difference. Leave it off to keep later edit positions fixed, which can limit extension.

3. For a still across the entire event park on the desired frame and use **Shift+R** or `Clip > Freeze Frame`. Trim the event to set the hold duration.

![Whole-clip freeze and a flat source-frame segment between moving ranges](./assets/diagram.svg)

4. For a local hold start with a moving clip. Press **Cmd+R** (Windows **Ctrl+R**) → percentage menu → `Freeze Frame`. Two speed points enclose a 0% segment.

5. Drag the second boundary to resize the hold. To undo a whole-clip freeze reopen Change Clip Speed and clear Freeze Frame.
