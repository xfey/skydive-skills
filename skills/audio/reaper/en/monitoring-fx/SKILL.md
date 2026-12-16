---
name: reaper-monitoring-fx
title: "Monitoring FX and the master render path"
description: "Keep headphone correction and monitoring analysis outside the exported master."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Monitoring FX", "Master", "Input FX"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 118"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=118"
  - title: "REAPER Videos · Bypassing Master Buss FX - Reference Mixes"
    url: "https://www.reaper.fm/videos.php#IQcCbj_cOnA"
---

# Monitoring FX and the master render path

1. Open `View > Monitoring FX` or **⇧-click** (**Shift-click**) the master track’s `FX` button. Check the window title before adding a plug-in.

2. Click `Add` and load a meter, correction EQ or headphone processor. The chain processes hardware playback and is shared across project tabs.

3. Put a measurement plug-in before correction to read the uncorrected feed. Move it after correction to measure the listening signal.

![Which processing prints](./assets/diagram.svg)

4. Open the plug-in pin connector to target a particular output pair on interfaces with multiple monitor feeds.

5. In **?** > `Main` run `Monitoring FX: Toggle bypass` for a whole-chain comparison. Monitor effects can still add playback latency.

6. For processing that must appear in a `Master mix` render, open the master `FX` normally and add it there. Standard file rendering excludes monitoring FX.
