---
name: lightroom-classic-previews-performance
title: "Library previews, Camera Raw cache and disk usage"
description: "Library preview size determines browsing cost, while Camera Raw cache capacity affects repeated Develop rendering."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Previews", "Cache", "Performance", "1:1"]
sources:
  - title: "How to specify import options in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/import-photos/photo-video-import-options.html"
  - title: "Optimize Lightroom performance"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/technical-support/performance-guidelines/optimize-performance-lightroom.html"
  - title: "How to use Smart Previews to view and edit photos in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/viewing-photos/lightroom-smart-previews.html"
---

# Library previews, Camera Raw cache and disk usage

**Import > File Handling > Build Previews** offers **Embedded & Sidecar** for immediate camera previews or **Standard** for Lightroom-rendered browsing. Color can change when Lightroom replaces an embedded preview.

1. In **Lightroom Classic > Catalog Settings** (Windows **Edit > Catalog Settings**) open the previews settings. Choose Auto or a standard size close to the longest display dimension.
2. For focus checks select a batch in Grid and choose **Library > Previews > Build 1:1 Previews**. This trades initial processing and disk space for faster full-size zooming.

![Embedded · Standard · 1 : 1](./assets/controls.svg)

3. Set a discard interval for 1:1 previews or choose **Library > Previews > Discard 1:1 Previews** after culling. Smart Previews are a separate offline editing resource.
4. Under **Preferences > Performance > Camera Raw Cache Settings**, choose fast local storage and increase the maximum size for frequently revisited raws. This cache serves Develop independently of Library previews.
