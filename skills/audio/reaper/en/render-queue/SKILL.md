---
name: reaper-render-queue
title: "Queued renders and project snapshots"
description: "Queue several output configurations and replace stale jobs after project edits."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Render queue", "Presets", "Snapshot"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 421"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=421"
  - title: "REAPER Videos · The Render Queue"
    url: "https://www.reaper.fm/videos.php#A9EQGs2mUVc"
---

# Queued renders and project snapshots

1. Open `File > Render…` **⌥⌘R** (**Ctrl+Alt+R**). Choose source, range, output format and a distinct filename for the first job.

2. Use `Presets` to recall format settings alone or a wider setup including bounds and output. Check the directory after loading a preset that stores paths.

3. Click `Add to render queue`. The job captures the project state and render settings at that moment. External media and plug-ins still need to be available when it runs.

![Each job holds its settings](./assets/diagram.svg)

4. Change the format, source or bounds and add another job. Include a distinguishing suffix for jobs that share a directory and extension.

5. Open `File > Queued Renders` or run `File: Open render queue` from **?** > `Main`. After a mix revision use `Remove selected` on the old job and add the revised state again. Saving the project alone leaves queued snapshots unchanged.

6. **⌘-click** (**Ctrl-click**) jobs for `Render selected` or choose `Render all`. Completed entries leave the queue. Failed entries can be retried after resolving missing paths.
