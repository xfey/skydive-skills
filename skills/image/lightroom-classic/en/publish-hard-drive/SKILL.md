---
name: lightroom-classic-publish-hard-drive
title: "Hard Drive Publish Services and republish queues"
description: "Publish Services tracks new, edited and removed photos relative to a persistent output folder."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Publish Services", "Hard Drive", "Republish"]
sources:
  - title: "Export to hard drive using publish services"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/export-photos/export-hard-drive-using-publish.html"
  - title: "How to export Lightroom Classic files to disk or CD"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html"
---

# Hard Drive Publish Services and republish queues

**Library > Publish Services > Hard Drive > Set Up** opens Publishing Manager. Give the connection a description and choose a dedicated output folder.

1. Set file naming, format, size, metadata and sharpening once, then click **Save**. To revise them use **Publish Services > + > Hard Drive > Edit Settings**.

2. Right-click the connection and choose **Create Published Folder** for manual additions or **Create Published Smart Folder** for metadata-driven membership.

![New · Published · Edit → republish](./assets/controls.svg)

3. Drag thumbnails into the regular folder. Open it and click **Publish** to render new photos. Later Develop edits move files into **Modified Photos To Republish**.

4. Removing a published member queues **Deleted Photos To Remove**. Review that queue before publishing again. The next publish removes those output copies and keeps the source originals.
