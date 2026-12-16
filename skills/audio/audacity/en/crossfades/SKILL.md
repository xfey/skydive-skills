---
name: audacity-crossfades
title: "Adjustable fades and clip or track crossfades"
description: "Set fade endpoints and curvature, join adjacent clips or blend an overlap between tracks."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Adjustable Fade", "Crossfade Clips", "Crossfade Tracks"]
sources:
  - title: "Audacity Manual · Adjustable Fade"
    url: "https://manual.audacityteam.org/man/adjustable_fade.html"
  - title: "Audacity Manual · Crossfade Clips"
    url: "https://manual.audacityteam.org/man/crossfade_clips.html"
  - title: "Audacity Manual · Crossfade Tracks"
    url: "https://manual.audacityteam.org/man/crossfade_tracks.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Adjustable fades and clip or track crossfades

Use one gain curve for a single passage. A crossfade needs outgoing and incoming material at the transition.

1. Select the full fade duration and open `Effect > Fading > Adjustable Fade`. Choose `Fade Type` and use `Start/End as` for percent or dB units.

2. `Mid-fade Adjust (%)` bends the curve without changing the endpoints. `Handy Presets (override controls)` takes precedence over manual settings.

3. For `Crossfade Clips` under `Effect > Fading`, select similar lengths across two clips on **one track**. Start and end inside audio. Hidden audio at the join is discarded.

![Adjustable Fade One curve · Crossfade Clips Join on one track · Crossfade Tracks Two-track overlap](./assets/diagram.svg)

4. For `Crossfade Tracks`, overlap two tracks in time and select the overlap across both. By default the upper track fades out and the lower fades in.

5. `Constant Gain` uses linear ramps. `Constant Power 1` can reduce a midpoint dip for unrelated signals. Correlated material may peak higher in the middle.
