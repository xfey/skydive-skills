---
name: reaper-region-render-matrix
title: "Region Render Matrix and filename wildcards"
description: "Select track and region intersections and generate distinct output names for each."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Region Render Matrix", "Wildcards", "Stems"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 422"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=422"
  - title: "REAPER Videos · 16. Rendering"
    url: "https://www.reaper.fm/videos.php#S5zSy-fOu2s"
---

# Region Render Matrix and filename wildcards

1. Create regions from time selections with **⇧R** (**Shift+R**). Name them, then open `File > Region Render Matrix`.

2. Click cells where track rows meet region columns. Each checked intersection requests an output. Check `Master mix` for regions needing a complete mix.

3. Right-click for whole-track or whole-region assignments. Use `Render…` and set `Source` to `Region render matrix`. Enable `Via master` to process individual tracks through the master.

![Four enabled outputs](./assets/diagram.svg)

4. Set `Bounds` to `All project regions` to include every checked region or `Selected regions` to limit the set further. Unchecked tracks stay excluded.

5. In `File name` enter `$region-$track-$filenumber[01]`. The counter disambiguates repeated names. For `Selected media items` use `$item` for the take name.

6. Open `Wildcards > Wildcard help…` and inspect the expanded names. If `$lufs` is absent or remains literal, use `Export HTML stats` for measured LUFS-I and keep the file counter.
