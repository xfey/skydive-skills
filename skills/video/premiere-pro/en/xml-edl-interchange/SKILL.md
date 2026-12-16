---
name: premiere-pro-xml-edl-interchange
title: "Sequence Interchange: Final Cut Pro XML and CMX 3600 EDL"
description: "Transfer timeline decisions, preserve source identifiers and check translated edits against a reference."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Final Cut Pro XML", "EDL", "CMX 3600", "conform", "timecode"]
sources:
  - title: "Export projects as Final Cut Pro XML in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/export-a-project-as-a-final-cut-pro-xml-file.html"
  - title: "Export projects as EDL files in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/export-a-project-as-an-edl-file.html"
  - title: "Simplify sequences in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-sequence/simplify-sequence.html"
---

# Sequence Interchange: Final Cut Pro XML and CMX 3600 EDL

XML describes a layered edit. EDL lists track events by reel and timecode. Both need access to the referenced media.

1. Activate the sequence. For a reduced copy use **Sequence > Simplify Sequence**. Keep a reference movie with matching start timecode and frame rate for conform checks.

2. Use **File > Export > Final Cut Pro XML** for compatible layered timelines. Premiere writes Final Cut Pro 7 XML. Modern .fcpxml requires conversion.

3. Read **FCP Translation Results** for affected timecodes. Merged clips can become nests. Render unsupported effects into intermediates if the destination must reproduce their appearance.

![Timeline structure and interchange](./assets/controls.svg)

4. For a simple track use **File > Export > EDL**. Choose the video and audio tracks in **EDL Export Settings (CMX 3600)**. Keep reel IDs unique. Use **32-character names** if both systems support longer IDs.

5. Import the returned compatible XML or EDL via **Cmd+I** (Windows **Ctrl+I**), relink the media and compare cut frames, dissolves and speed changes against the reference.
