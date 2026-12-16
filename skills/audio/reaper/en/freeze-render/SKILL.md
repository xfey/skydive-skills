---
name: reaper-freeze-render
title: "Freeze, render stems or apply FX to items"
description: "Choose between reversible track processing, a separate stem and a printed take."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Freeze", "Stem render", "Apply FX", "Take"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 119"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=119"
  - title: "REAPER Videos · Freezing Parts of an FX Chain"
    url: "https://www.reaper.fm/videos.php#wiwU6F2fhhQ"
---

# Freeze, render stems or apply FX to items

1. Right-click a track panel and open `Render/freeze tracks`. Choose `Freeze tracks to stereo` to replace playback with a pre-fader render and store the live chain for recall.

2. Use multichannel freeze when later sends or FX need more than 1/2. A stereo freeze retains just the stereo render.

3. For partial freeze select the last processor to print in the FX chain. Open `Edit > Freeze track > Freeze track to stereo, up to last selected FX`. Later inserts remain live.

![Where the result lands](./assets/diagram.svg)

4. Use `Render/freeze tracks > Unfreeze tracks` to restore one layer. Each additional freeze creates another layer to unwind.

5. `Render tracks to stereo stem tracks (and mute originals)` creates separate tracks. Keep the originals muted while auditioning their replacements to avoid doubling.

6. Right-click selected media and use `Apply track/take FX to items as new take` to print locally. Check for any live track processors that would process the printed take again.
