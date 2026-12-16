---
name: reaper-batch-converter
title: "Batch File/Item Converter and channel formats"
description: "Convert mixed source files or selected items with a shared naming, FX and resampling setup."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Batch File/Item Converter", "Sample rate", "Channels", "FX"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 423"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=423"
  - title: "REAPER Videos · The Batch/File Item Converter"
    url: "https://www.reaper.fm/videos.php#utvZdKixbsc"
---

# Batch File/Item Converter and channel formats

1. Open `File > Batch File/Item Converter`. In **?** > `Main`, select `File: Batch file converter`. Check **⇧⌘F** (**Ctrl+Shift+F**) with `Find shortcut…` and use `Add…` to bind it if free.

2. Choose `Add > Add files…` for disk sources or `Add selected media item(s)` for the arrange selection. Sort the input list by rate or channels to identify mixed formats.

3. Pick a destination folder and use `$source-converted` for distinct filenames. `Overwrite original files` replaces the source files in place.

![Channel conversion](./assets/diagram.svg)

4. Keep `Channels` at `Source` to preserve each layout. Mono sums to one channel, while exploding a stereo source produces separate left and right mono files.

5. Specify the sample rate and resample mode when changing rates. Choose output format and bit depth or codec quality. Enable `Use FX` to apply a shared chain.

6. Open `Postprocess…` for loudness, trimming and padding. Check the output preview and click `Convert all` with the displayed item count.
