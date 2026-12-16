---
name: final-cut-pro-proxy-handoff
title: "Proxy-only library handoff and reconnection"
description: "Transfer a lightweight project and return its edit decisions to the original library."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["proxy-only", "Copy Project to Library", "offline editing"]
sources:
  - title: "Apple · Create a proxy-only project"
    url: "https://support.apple.com/guide/final-cut-pro/create-a-proxy-only-project-vere88b1ee9f/mac"
  - title: "Apple · Relink clips to media files"
    url: "https://support.apple.com/guide/final-cut-pro/relink-clips-to-media-files-ver26f5c8c9/mac"
  - title: "Apple · Manage Motion content"
    url: "https://support.apple.com/guide/final-cut-pro/manage-motion-content-ver37e11fb98/mac"
---

# Proxy-only library handoff and reconnection

A proxy library can carry full audio, stills and alpha video where proxy generation is unavailable.

1. Select the browser project and choose `File > Copy Project to Library > New Library`. Name the portable library and select a destination volume.

2. Under Include choose Media and select Proxy Media. Set Media Destination to portable storage. Click Transcode if requested and follow progress with **⌘9**.

![Outbound media and return edits · Original library / Portable library / Project + proxies / Edited project](./assets/diagram.svg)

3. Open the copy with `View > Media Playback > Proxy Only`. Consolidate custom Motion content into the library when it must travel with the project.

4. Copy the edited project back to the original library and choose `Project without media`. If new sources were imported while away include their originals. Restore Optimized/Original playback.
