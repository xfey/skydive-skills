---
name: after-effects-profile-disk-cache
title: "Composition Profiler and disk cache settings"
description: "Read per-layer render times, isolate costly effects and configure storage for reusable frames."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Composition Profiler", "Render Time", "disk cache", "performance"]
sources:
  - title: "View detailed performance information for composition"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-compositions/composition-profiler/composition-profiler.html"
  - title: "Setting preferences in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/get-started/preferences-and-settings/preferences.html"
  - title: "School of Motion • What is the After Effects Disk Cache"
    url: "https://schoolofmotion.com/blog/after-effects-disk-cache"
---

# Composition Profiler and disk cache settings

A slow first render and a slow replay have different causes. Compare uncached frames at the same resolution.

1. Park on a complex frame and fix the Composition viewer resolution. Turn off **Adaptive Resolution**. Click the snail icon at the lower left of **Timeline** to show **Render Time**.

2. Expand the slowest layer and **Effects**. For a nested comp open its timeline to find the expensive inner operation. Cached readings can understate the first render cost.

![Frame cost · Layer total · Effect cost · Cached frames](./assets/diagram.svg)

3. Toggle the suspect effect’s **fx** switch and compare nearby uncached frames of similar complexity. Restore it and consider pre-rendering a stable, reused branch.

4. Open `After Effects > Settings > Disk` (Windows `Edit > Preferences > Disk`). Earlier builds group this under **Media & Disk Cache**. Select **Enable Disk Cache** and use **Choose Folder** on a fast SSD.

5. Set **Maximum Disk Cache Size** below available space, leaving headroom for sources and renders. Preview the same work area twice. Blue cache indicators show disk-resident frames available for reuse.
