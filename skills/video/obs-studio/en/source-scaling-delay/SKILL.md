---
name: obs-studio-source-scaling-delay
title: "Source scaling and render delay"
description: "Resize a source before later filters and delay an early picture by a measured number of frames."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Scaling/Aspect Ratio", "Render Delay", "Scale Filtering"]
sources:
  - title: "Scaling/Aspect Ratio Filter"
    url: "https://obsproject.com/kb/scaling-aspect-ratio-filter"
  - title: "Render Delay Filter"
    url: "https://obsproject.com/kb/render-delay-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Source scaling and render delay

Scaling a source before a pixel-based effect changes that effect’s working resolution. Render delay holds rendered video frames in memory.

1. Right-click a source and open `Filters`. In `Effect Filters` add `Scaling/Aspect Ratio`. Use `Resolution` for a fixed size such as 960x540 or an aspect ratio such as 16:9.

2. Under `Scale Filtering` use `Point` for hard pixel edges, `Bicubic` for smoother resizing or `Lanczos` for a sharper result. Scaling a 4∶3 picture directly to 16∶9 changes proportions.

3. For one placement only, use the source row’s `Scale Filtering` with its transform. A source filter affects all references.

![Half-size frames buffered for three intervals at 60 fps](./assets/diagram.svg)

4. When video leads audio add `Render Delay` and enter `Delay` in milliseconds (0–500 per filter). **1000 × early frames / fps** gives 50 ms for three frames at 60 fps.

5. Place scaling before delay to buffer fewer pixels. If audio leads, use `Edit > Advanced Audio Properties` and add positive `Sync Offset` to that input instead.
