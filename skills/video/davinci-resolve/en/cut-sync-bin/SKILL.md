---
name: davinci-resolve-cut-sync-bin
title: "Cut Sync Bin and timecode-based Source Overwrite"
description: "Align camera sources and place synchronized cutaways over a continuous base edit."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Cut", "Sync Bin", "Source Overwrite", "Camera #"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 563–564, 570–574"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=563"
---

# Cut Sync Bin and timecode-based Source Overwrite

Source Overwrite places a source by overlapping source timecode or saved sync. The base clip stays intact underneath.

1. On Cut (**Shift+3**) group angles in one bin. Assign a distinct `Camera #` in Metadata to each camera. Reuse that ID for clips from the same camera.

2. For unmatched clocks open the Media Pool’s `Sync Clips` window. Choose `Audio` for common sound or `In Point` for matching marks, click `Sync`, adjust offsets and click `Save Sync`.

3. Edit a base clip to track 1. Park inside it and click `Sync Bin`. The viewer presents the available angles for this instant. Turn on `Video Only` to retain base audio.

![Source timecode aligns camera B above continuous camera A audio](./assets/diagram.svg)

4. Click an angle. Its In follows the timeline position with a default five-second selection. Mark a new Out with **O** and click `Source Overwrite`.

5. For direct timecode placement mark just the source range and clear timeline marks. With no matching overlap, Source Overwrite cannot place the source.
