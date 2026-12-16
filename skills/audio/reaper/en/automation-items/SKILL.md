---
name: reaper-automation-items
title: "Automation item loops, pools and LFO shapes"
description: "Repeat envelope patterns and vary their depth without redrawing points."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Automation items", "Pool", "LFO", "Amplitude"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 383"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=383"
  - title: "REAPER Videos · Automation Items (Pooled)"
    url: "https://www.reaper.fm/videos.php#k7TlVPZhgds"
  - title: "Cockos · REAPER User Guide 7.86 · p. 384"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=384"
---

# Automation item loops, pools and LFO shapes

1. Show a track envelope with **V** for volume. **⌥-drag** (**Alt-drag**) below its line to draw an automation item. Tempo envelopes do not support these items.

2. Double-click the item’s title bar for `Automation Item Properties`. Enable looping and extend the right edge to repeat the source. Edits to a cycle recur in each repeat.

3. Choose `LFO shape` such as sine or triangle. `Frequency` sets the number of cycles in the source. `Baseline` sets the center and `Amplitude` the excursion.

![One shape, two depths](./assets/diagram.svg)

4. **⌥-drag** (**Alt-drag**) a title-bar edge to stretch the pattern. Use the same modifier on the title-bar body to slip its contents.

5. **⌘-drag** (**Ctrl-drag**) the title bar for an independent copy. **⌥⌘-drag** (**Ctrl+Alt-drag**) creates a pooled copy sharing point edits.

6. In **?** > `Main` inspect `Options: Automation item baseline/amplitude edits affect pooled copies`. To separate one item run `Envelope: Remove automation items from pool (unpool)`.
