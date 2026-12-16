---
name: davinci-resolve-media-management-trim
title: "Media Management copy, transcode and trim handles"
description: "Consolidate timeline sources, preserve extra frames and decide whether the timeline relinks to the copies."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Media Management", "Transcode", "handles", "consolidation"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 994–1000"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=994"
---

# Media Management copy, transcode and trim handles

Media Management collects source media for continued editing. A supported trim copy preserves the original encoding. Transcode creates media in a chosen codec.

1. On Edit (**Shift+4**), choose `File > Media Management > Timelines`. Select the timelines to collect and browse to the destination. Entire Project broadens the scope beyond that selection.

2. Choose `Copy` to preserve encoding or `Transcode` to set format and codec. Used media copies whole files referenced by the selected timelines.

3. Choose the trim option to keep used ranges plus handles. At **24 fps**, **12** frames add up to half a second on each side, bounded by the source ends.

![Separate handles and a consolidated span across two source ranges](./assets/diagram.svg)

4. Enable `Consolidate multiple edit segments into one media file` to keep repeated uses together. The retained span may include unused material between distant edits.

5. `Relink to new files` switches the selected timeline to the destination media. Leave it off for an independent handoff. Unsupported trim formats may require whole-file copies.
