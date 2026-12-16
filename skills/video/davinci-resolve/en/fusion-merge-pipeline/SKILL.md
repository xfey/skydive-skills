---
name: davinci-resolve-fusion-merge-pipeline
title: "Fusion MediaIn, Merge apply modes and MediaOut"
description: "Wire background, foreground and mask inputs and distinguish alpha compositing from RGB blend math."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Fusion", "MediaIn", "Merge", "MediaOut", "Apply Mode"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1341–1343, 1652–1655, 2162–2168"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1341"
---

# Fusion MediaIn, Merge apply modes and MediaOut

The primary **MediaOut** returns the composite to Resolve. Sending a node to viewer 1 or 2 previews that branch independently of the output.

1. In Fusion (**Shift+5**), start from a timeline clip’s MediaIn1. Drag another clip from the Media Pool into empty node space for `MediaIn2`. Press **Shift+Space** and add `Merge`.

2. Connect MediaIn1 to yellow Background, MediaIn2 to green Foreground and Merge to MediaOut1. The background sets the frame dimensions. A blue Effect Mask limits the merge.

3. With `Apply Mode > Normal` and `Operator > Over`, foreground alpha controls coverage. Adjust Center and Size on Merge to place only the foreground.

![Yellow background, green foreground and blue effect mask feed Merge before MediaOut](./assets/diagram.svg)

4. For opaque channels in **0–1**, Multiply gives **A × B** with white neutral. Screen gives **1 − (1 − A)(1 − B)** with black neutral.

5. `Blend` at **0** passes the background and **1** applies the full composite. Send the foreground to **1** and MediaOut1 to **2** to compare alpha edges.
