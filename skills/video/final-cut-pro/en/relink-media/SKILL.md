---
name: final-cut-pro-relink-media
title: "Relink moved originals and replacement proxies"
description: "Repair broken file references while keeping original and proxy paths separate."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Relink Files", "Locate All", "missing media"]
sources:
  - title: "Apple · Relink clips to media files"
    url: "https://support.apple.com/guide/final-cut-pro/relink-clips-to-media-files-ver26f5c8c9/mac"
  - title: "Apple · Locate source media files"
    url: "https://support.apple.com/guide/final-cut-pro/locate-source-media-files-verb6acba30/mac"
  - title: "Apple · Create optimized and proxy files"
    url: "https://support.apple.com/guide/final-cut-pro/create-optimized-and-proxy-files-verb8e5f6fd/mac"
---

# Relink moved originals and replacement proxies

A missing proxy warning can mean that no proxy was ever generated. Test playback with original media first.

1. Select the affected clips, event or library. Choose `File > Relink Files > Original Media` or `Proxy Media` to target the right representation.

2. Use the missing list for offline items or All for intentional replacement. Click `Locate All` for a moved folder or `Locate Selected` for a subset.

![Relink each representation separately · Browser clip / Original Media / Camera files / Proxy Media / Proxy files](./assets/diagram.svg)

3. Point to a known matching file. Final Cut Pro infers nearby matches from names and folder structure. Replacements need compatible media type, frame rate, channels and range coverage.

4. Remove an incorrect proposed match with **Delete** before clicking Relink Files. Select a repaired browser clip and use **⇧⌘R** to reveal the target in Finder.
