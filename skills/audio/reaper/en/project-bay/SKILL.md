---
name: reaper-project-bay
title: "Project Bay references and directory cleanup"
description: "Distinguish timeline instances, retained sources and files outside the current project’s references."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Project Bay", "Source Media", "Retain", "Clean directory"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 221"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=221"
  - title: "REAPER Videos · Cleaning Up & Deleting Unused Files"
    url: "https://www.reaper.fm/videos.php#93PmxVjqZBI"
  - title: "Cockos · REAPER User Guide 7.86 · p. 453"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=453"
---

# Project Bay references and directory cleanup

1. Open `View > Project Media/FX Bay`. Select the current project in the bay selector. `Source Media` lists sources and `Media Items` lists their instances.

2. Use the filter and preview controls to identify a file. One source can support many trimmed items, so removing one item may leave other references.

3. Set `Retain` on a source to keep its bay entry when the last instance is removed. Drag it back to arrange view to reuse it. Retaining an entry does not make a file backup.

![Three different scopes](./assets/diagram.svg)

4. For a self-contained copy use `File > Save project as…`, create a project subdirectory and enable `Copy all media into project directory`. Check the resulting source paths.

5. `File > Clean current project directory…` lists candidates based on the current project. Another version, subproject or unrelated session in that folder may still reference them.

6. Inspect the directory and select only confirmed discards. Choose the trash or recycle option when available before `Remove selected files`. This operation affects files on disk.
