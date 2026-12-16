---
name: final-cut-pro-render-cache
title: "Background rendering and generated file cleanup"
description: "Render demanding sections on demand and reclaim cache space by scope."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Render Selection", "Background Tasks", "cache"]
sources:
  - title: "Apple · Background rendering"
    url: "https://support.apple.com/guide/final-cut-pro/background-rendering-ver717f3ca3/mac"
  - title: "Apple · Manage render files"
    url: "https://support.apple.com/guide/final-cut-pro/manage-render-files-ver68a8c250/mac"
  - title: "Apple · View background tasks"
    url: "https://support.apple.com/guide/final-cut-pro/view-background-tasks-ver64e71609/mac"
  - title: "Apple · Playback settings"
    url: "https://support.apple.com/guide/final-cut-pro/playback-settings-verb8e60ab7/mac"
---

# Background rendering and generated file cleanup

Render files cache a timeline result. Transcoded media represents source clips and has separate deletion controls.

1. In `Final Cut Pro > Settings > Playback` (**⌘,**) adjust Background Render and its idle delay. Disable it during rapid revisions to avoid repeated rendering.

2. Select clips and press **⌃R** for Render Selection. Use **⌃⇧R** for all sections needing rendering. Subsequent changes invalidate affected frames.

![Generated library files · Render files / Unused / All / Optimized / Proxy](./assets/diagram.svg)

3. Press **⌘9** to expand the rendering task and inspect progress separately from transcoding and sharing.

4. Select a library and use `File > Delete Generated Library Files`. Enable only Delete Render Files. Unused preserves current renders. All clears them for regeneration. Leave proxy and optimized boxes off to retain transcodes.
