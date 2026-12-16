---
name: audacity-scrub-seek
title: "Scrubbing and seeking by pointer"
description: "Scan forward or backward continuously or skip between short excerpts to locate a transition."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Scrub Ruler", "Scrub", "Seek"]
sources:
  - title: "Audacity Manual · Scrubbing and Seeking"
    url: "https://manual.audacityteam.org/man/scrubbing_and_seeking.html"
  - title: "Audacity Manual · Transport Menu: Scrubbing"
    url: "https://manual.audacityteam.org/man/transport_menu_scrubbing.html"
  - title: "Audacity Manual · Playback Preferences"
    url: "https://manual.audacityteam.org/man/playback_preferences.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Scrubbing and seeking by pointer

Scrubbing changes playback speed. Seeking samples separated sections of the track.

1. Choose `Transport > Scrubbing > Scrub`. Move to the right of the start to hear forward audio or to the left for reverse.

2. With an unpinned head move farther from the head to speed up. Approach it to slow down over a transient.

3. For pinned scrubbing turn off `Always scrub unpinned` in `Preferences > Playback`. Speed follows the distance from the fixed playhead.

![Scan backward ← Continuous · Scan forward Continuous → · Seek Skip intervals](./assets/diagram.svg)

4. Choose `Transport > Scrubbing > Seek` for longer jumps. Greater pointer distance skips more audio between excerpts.

5. Enable `Transport > Scrubbing > Scrub Ruler`. Click there and move to scrub, hold and drag to seek, then release to resume scrubbing.
