---
name: reaper-render-sources
title: "Render sources, master processing and bounds"
description: "Choose the signal path and decide whether tracks, items or edit areas define the files."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Render to File", "Stems", "Bounds", "Razor edit areas"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 419"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=419"
  - title: "REAPER Videos · Adjusting the Render Bounds"
    url: "https://www.reaper.fm/videos.php#vgbKG9UCVcU"
  - title: "Cockos · REAPER User Guide 7.86 · p. 416"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=416"
---

# Render sources, master processing and bounds

1. Open `File > Render…` **⌥⌘R** (**Ctrl+Alt+R**). In `Render to File` set `Source` before `Bounds` because some sources determine their own time spans.

2. `Master mix` includes master processing. `Selected tracks (stems)` writes individual track outputs with track FX, fader and pan. `Master mix and stems` requests both.

3. Enable `Via master` to pass each track through its parent and master path. `With master FX` applies the master chain directly after track FX. Separate compression can change the recombined mix.

![Output count for one time range](./assets/diagram.svg)

4. `Selected media items` uses item edges. `Razor edit areas` follows the drawn rectangles. Choose `As one file` where offered to combine ranges instead of exporting each separately.

5. For a mix choose `Entire project`, `Time selection`, `All project regions` or `Selected regions`. `=START` and `=END` markers can limit the entire-project range.

6. Set `Directory`, `File name`, sample rate, channels and output format. Add a tail for decays beyond a cut. Inspect the output file list before clicking the render button.
