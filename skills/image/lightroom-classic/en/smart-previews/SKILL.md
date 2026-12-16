---
name: lightroom-classic-smart-previews
title: "Smart Previews for offline Develop work"
description: "Smart Previews are reduced DNG proxies that let Develop write edits to the same catalog while originals are offline."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Smart Previews", "Offline", "DNG", "Previews"]
sources:
  - title: "How to use Smart Previews to view and edit photos in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/viewing-photos/lightroom-smart-previews.html"
  - title: "How to specify import options in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/import-photos/photo-video-import-options.html"
  - title: "Optimize Lightroom performance"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/technical-support/performance-guidelines/optimize-performance-lightroom.html"
---

# Smart Previews for offline Develop work

**Library > Previews > Build Smart Previews** builds proxies for selected originals. At import use **File Handling > Build Smart Previews**.

1. Read the status below the Histogram. **Original + Smart Preview** means both are present. Standard and 1:1 previews speed Library browsing but cannot substitute for a Develop source.
2. Keep **Smart Previews.lrdata** beside the catalog. Disconnect the original drive and press **D**. The Smart Preview has a maximum long edge of 2560 px.

![Original + proxy · Offline edits · Full-size export](./assets/controls.svg)

3. Reconnect the drive at its old path. Catalog adjustments automatically apply to the full source. Inspect sharpening and noise at 100% on the original before full-size output.
4. **Library > Previews > Discard Smart Previews** reclaims proxy space while keeping edits. Leave proxies available for any files still needed offline.
