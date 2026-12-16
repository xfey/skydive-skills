---
name: reaper-fx-browser
title: "FX Browser folders and reusable chains"
description: "Filter the plug-in list, save dynamic searches and recall ordered processors with settings."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["FX Browser", "Smart folder", "FX chains", "RfxChain"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 111"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=111"
  - title: "REAPER Videos · The Search Filters"
    url: "https://www.reaper.fm/videos.php#27y1nA0gTR4"
---

# FX Browser folders and reusable chains

1. Click track `FX` then `Add`. Select `All Plugins` in the browser and type in `Filter`. A selected format or folder narrows the search first.

2. Combine terms with uppercase operators such as `delay OR echo` or `delay NOT tape`. Clear the filter to see everything in the selected branch.

3. Right-click `Folders`, choose `Add folder`, name it and drag plug-ins from the results into it. One plug-in can appear in several folders.

![What gets saved](./assets/diagram.svg)

4. For a dynamic list, enable `Smart folder` in the new folder dialog and enter the filter expression. Newly scanned matches appear automatically.

5. Double-click a result to insert it. Drag entries in the chain to change processing order. The checkboxes toggle individual bypass.

6. Use **⌘S** (**Ctrl+S**) in the FX window for `Save FX Chain…` or choose `FX > Save selected FX as chain…`. Recall the `.RfxChain` from `FX Chains` in the browser.
