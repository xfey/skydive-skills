---
name: ableton-live-follow-actions
title: "Follow Actions for clips and scenes"
description: "Set group boundaries, schedule transitions by loop or elapsed time and weight two actions."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Follow Actions", "Scenes", "Probability"]
sources:
  - title: "Ableton · Live 12 · Launching Clips"
    url: "https://www.ableton.com/en/live-manual/12/launching-clips/#follow-actions"
---

# Follow Actions for clips and scenes

A vertical run of Session clips forms a group. An empty slot separates groups and changes the reach of relative actions.

1. Open launch controls or Scene View. Enable `Follow Actions` with **Shift+Enter**. Stripes on the launch button mark an active assignment.

2. For clips, `Linked` counts clip lengths or loop passes. `Unlinked` uses bars, beats and sixteenths. Scenes use elapsed time.

3. Choose actions A and B. The slider divides **100%** between them. A zero-weight action never runs.

![Transition after playback](./assets/diagram.svg)

4. Next wraps to the first clip. Any allows repeats. Other avoids the current clip when alternatives exist. Jump takes a numbered destination.

5. An explicit clip quantization interval can delay the transition. Use the global Follow Actions switch beside `Back to Arrangement` to suspend transitions without clearing assignments.
