---
name: premiere-pro-caption-streams
title: "Caption Export: Embedded Streams, SCC, MCC and SRT"
description: "Match caption track standards to compatible embedded streams and sidecar file formats."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["caption export", "CEA-608", "CEA-708", "SCC", "MCC", "SRT"]
sources:
  - title: "Export caption tracks in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/export-caption-tracks.html"
  - title: "Export captions in Premiere Pro"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/export-captions.html"
  - title: "Supported caption file formats in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-captions/supported-file-formats-for-captions.html"
---

# Caption Export: Embedded Streams, SCC, MCC and SRT

Track format, active tracks and the chosen export container determine which streams appear in the export list.

1. Press **Cmd+M** (Windows **Ctrl+M**). Choose the output **Format**, then open **Captions > Export Options**. Check **Caption Tracks** after changing formats.

2. **Embed in Output File** requires a compatible container and caption type. Supported streams include CEA-608 and CEA-708 channels or a single OP-47 stream.

3. Choose **Create Sidecar File**. SCC accepts 608 tracks. MCC accepts 608 and 708 and can carry multiple streams. The format filters the selectable tracks.

![Sidecar format and stream capacity](./assets/controls.svg)

4. SRT carries one stream per file. With multiple tracks enabled, the lowest-numbered active track is selected by default. Select each language explicitly for separate exports.

5. For captions alone use **Window > Text > Captions > … > Export**. Choose SRT for timed subtitles, CSV for a table or text for plain copy.
