---
name: davinci-resolve-paste-attributes-timing
title: "Paste Attributes and keyframe timing across clip lengths"
description: "Transfer selected Inspector settings and preserve or rescale animation timing on multiple clips."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Paste Attributes", "Maintain Timing", "Stretch to Fit", "Ripple Sequence"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1014–1016"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1014"
---

# Paste Attributes and keyframe timing across clip lengths

Paste Attributes copies a snapshot. Each recipient can be edited independently after pasting.

1. On Edit (**Shift+4**), select the source and press **Cmd+C** (Windows **Ctrl+C**). Select the destination clips and press **Option+V** (Windows **Alt+V**) or `Edit > Paste Attributes`.

2. Check only the required video or audio attributes. Leave transforms unchecked when copying only a plugin to preserve each clip’s framing.

3. Choose `Keyframe Options > Maintain Timing` to retain the original intervals. A 12-frame transition stays 12 frames. Later keys may fall outside a shorter destination.

![Original and stretched keyframe spacing on a longer destination](./assets/diagram.svg)

4. `Stretch to Fit` scales key spacing to the recipient’s duration. Doubling the clip length roughly doubles the time between keys.

5. For Speed Effects use `Ripple Sequence` to move following edits with changed durations. Click `Apply` and open Keyframes to locate the resulting endpoints.
