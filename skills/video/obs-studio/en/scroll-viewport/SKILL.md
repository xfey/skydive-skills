---
name: obs-studio-scroll-viewport
title: "Scroll speed and viewport limits"
description: "Calculate a repeat period from source size and speed and restrict the visible scrolling area."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Scroll", "Horizontal Speed", "Loop"]
sources:
  - title: "Scroll Filter"
    url: "https://obsproject.com/kb/scroll-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Scroll speed and viewport limits

The Scroll filter moves a texture through a viewport. The texture supplies the repeating unit and the viewport sets how much appears at once.

1. Right-click the source, open `Filters` and add `Scroll` under `Effect Filters`. Use a transparent margin in the input if repeats need a gap.

2. Set `Horizontal Speed` or `Vertical Speed` from −500 to 500 pixels per second. Zero stops an axis. Reverse the sign to reverse motion.

3. Enable `Limit Width` or `Limit Height` to crop the visible area. A width of 300 shows one quarter of a 1200-pixel strip at once.

![A 300-pixel viewport reveals one quarter of a 1200-pixel strip](./assets/diagram.svg)

4. With `Loop` enabled, **period = input length / absolute speed** along one moving axis. At 100 px/s a 1200-pixel strip repeats every 12 s.

5. Scaling before Scroll changes the input length and period. Scaling the scene item afterward changes the apparent speed and size together, preserving the period.
