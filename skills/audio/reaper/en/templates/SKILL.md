---
name: reaper-templates
title: "Track and project template scope"
description: "Reuse connected tracks in an open session or initialize a new project with saved settings."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Track templates", "Project templates", "Routing"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 63"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=63"
  - title: "REAPER Videos · Track Templates"
    url: "https://www.reaper.fm/videos.php#ipPjRkvYm34"
  - title: "Cockos · REAPER User Guide 7.86 · p. 233"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=233"
---

# Track and project template scope

1. Select related tracks together, including folder parents and returns. Choose `Track > Save tracks as track template…`.

2. The template retains track FX, levels, inputs and routing between included tracks. Sends and receives to tracks outside the selection are omitted.

3. Choose whether to include items and envelopes in the save dialog. Save the `.RTrackTemplate` under the track template directory for menu access.

![What the template restores](./assets/diagram.svg)

4. Use `Track > Insert track from template` to insert the set. `Offset track template items by edit cursor` shifts included content relative to the insertion point.

5. For an entire starting layout remove unwanted media from the working copy and choose `File > Project templates > Save project as template…`. Project settings and existing items are retained.

6. Choose its name under `File > Project templates` to start a project. To reuse it for every new project browse for the template under `Preferences > Project`.
