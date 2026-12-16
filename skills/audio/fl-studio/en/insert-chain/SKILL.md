---
name: fl-studio-insert-chain
title: "Insert order, Track EQ and stereo width"
description: "Trace the ten serial effect slots, adjust parallel mix per slot and collapse stereo width."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Effect slots", "Track EQ", "Stereo separation"]
sources:
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
  - title: "Image-Line · Effects Slots"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_plugin.htm"
  - title: "Image-Line · Mixer Track Effects"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_trackprops.htm"
---

# Insert order, Track EQ and stereo width

1. Open the Mixer (**F9**), select an insert and click an empty effect slot > `Select`. Audio flows down slots 1–10. A compressor below an EQ reacts to its tonal changes.

2. Choose `Slot menu > Move up` or `Move down` to reorder effects. In scrollable slot lists use **⇧+wheel**. Toggle its enable light for bypass or adjust its Mix level knob to blend processed and incoming signals.

3. The built-in three-band Track EQ follows the effects. Set low, mid and high gains, then tune frequency and bandwidth on the corresponding controls.

![Slots 1–10 → Serial processing · Track EQ → Three bands · Merge → Mono sum](./assets/diagram.svg)

4. Turn Stereo separation right toward merged mono, left to emphasize differences between left and right. Center preserves the incoming width.

5. The fader sets post-effect level. To change the signal driving slot 1, adjust the source Channel volume or the sending insert’s level instead.
