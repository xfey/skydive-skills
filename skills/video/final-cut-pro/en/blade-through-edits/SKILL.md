---
name: final-cut-pro-blade-through-edits
title: "Blade selection, through edits and Join Clips"
description: "Split one layer or every intersecting layer and remove continuous cuts."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Blade All", "through edit", "Join Clips"]
sources:
  - title: "Apple · Cut clips in two"
    url: "https://support.apple.com/guide/final-cut-pro/cut-clips-in-two-ver4e30479/mac"
  - title: "Apple · Detect and restore edits"
    url: "https://support.apple.com/guide/final-cut-pro/detect-and-restore-edits-verfe2eedc5f/mac"
  - title: "Apple · Keyboard shortcuts"
    url: "https://support.apple.com/guide/final-cut-pro/keyboard-shortcuts-ver90ba5929/mac"
  - title: "Apple · Final Cut Pro release notes"
    url: "https://support.apple.com/en-us/102825"
---

# Blade selection, through edits and Join Clips

A dotted boundary indicates consecutive frames from the same media on both sides.

1. Select the clips to cut. At the skimmer or playhead use `Trim > Blade` (**⌘B**). With nothing selected this targets the primary storyline.

2. Use **⇧⌘B** for Blade All across intersecting layers. For repeated cuts on individual clips press **B**, click each position, then press **A**.

![Source frame continuity · Through edit / After slip / Join](./assets/diagram.svg)

3. Select the dotted edit point itself and press **Delete**. Selecting a clip body instead removes its duration from the storyline.

4. Alternatively select both adjacent halves and choose `Trim > Join Clips`. A slip or ripple that breaks frame continuity prevents a through join.

5. From 12.3, use `Trim > Detect Edits` (**⇧E**) on a flattened video to recover hard cuts. Join false detections and blade missed transitions manually.
