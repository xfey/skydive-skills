---
name: reaper-dynamic-split
title: "Dynamic Split at transients or gate crossings"
description: "Preview slice points, preserve attacks and remove only sustained quiet intervals."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Dynamic split", "Transients", "Gate", "Hysteresis"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 150"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=150"
  - title: "Cockos · REAPER User Guide 7.86 · p. 189"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=189"
---

# Dynamic Split at transients or gate crossings

1. Right-click selected audio and choose `Item processing > Dynamic split items…`. Vertical lines preview cuts and dark shading identifies material marked for removal.

2. Use `At transients` for attacks. Adjust transient sensitivity and threshold until the preview separates intended onsets. Increase `Min slice length` to suppress closely spaced cuts.

3. For silence removal turn transient detection off and enable both `When gate opens` and `When gate closes`. Set `Threshold` above the noise floor and below quiet wanted passages.

![Gate slicing](./assets/diagram.svg)

4. Negative `Hysteresis` closes the gate below its opening level. Increase `Min silence length` to retain short pauses.

5. Use leading and trailing pads to protect attacks and decays. Enable `Remove silent areas` only when the shaded spans should disappear.

6. Choose the split action for separate items or `Add stretch markers` for timing edits that retain a continuous item. Apply the operation to commit the preview.
