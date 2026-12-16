---
name: ableton-live-limiter
title: "Limiter ceiling, Maximize and channel linking"
description: "Set peak handling, link gain reduction across channels and balance lookahead against latency."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Limiter", "True Peak", "Maximize"]
sources:
  - title: "Ableton · Live 12 · Live Audio Effect Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-audio-effect-reference/#limiter"
---

# Limiter ceiling, Maximize and channel linking

Place Limiter last on Main when controlling final peaks. Gain added downstream can exceed the chosen ceiling.

1. Set `Ceiling` for maximum level and raise `Input Gain` to drive limiting. `GR` shows the applied reduction.

2. In `Maximize`, lower `Threshold` for more level and use `Output` as the new upper limit. These controls replace Ceiling and Input Gain.

3. Choose `Standard` for conventional limiting, `Soft Clip` for saturation near the ceiling or `True Peak` to account for inter-sample peaks.

![Peak control and recovery](./assets/diagram.svg)

4. Set `Routing` to `L/R` or `M/S`. At **100% Link** both components share attenuation. At **0%** each reacts independently.

5. `Lookahead` offers **1.5, 3 or 6 ms**. Longer settings add latency. Set `Release` for recovery or enable `Auto` for signal-dependent timing.
