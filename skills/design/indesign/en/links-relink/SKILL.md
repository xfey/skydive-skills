---
name: indesign-links-relink
title: "Links status, folder relinking and embedded graphics"
description: "Resolve modified and missing sources, redirect a group of assets and inspect placed instances."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Links", "Update Link", "Relink to Folder", "Effective PPI"]
sources:
  - title: "Links panel overview"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/manage-links/links-panel-overview.html"
  - title: "Update, restore, and replace links"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/manage-links/update-restore-replace-links.html"
  - title: "Embed or unembed an image within the document"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/manage-links/embed-unembed-images.html"
  - title: "Graphics appear pixelated, fuzzy, or grainy"
    url: "https://helpx.adobe.com/indesign/desktop/troubleshoot/file-and-output-issues/pixelated-graphics.html"
---

# Links status, folder relinking and embedded graphics

A link records the external file and a placed instance. Repeated uses of one source can have different scaling and cropping.

1. **Inspect.** Open `Window > Links`. Expand repeated filenames and select an instance. Link Info shows the source path and effective PPI. Go To Link selects the placement on the page.

2. **Refresh.** Use Update Link for a modified original at the same path. For a missing file choose Relink and locate it. Enable Search for Missing Links in This Folder for other lost sources in the same directory.

![Update Link · New content at the same path · Relink to Folder · Match names at a different path](./assets/links-relink.svg)

3. **Redirect.** Select several entries and choose Relink to Folder in the panel menu. Match filenames in the replacement directory or specify a common new extension. Use Show Import Options on an individual relink to change a PDF page or crop.

4. **Embed.** Embed Link stores a copy inside the INDD and stops external updates. Unembed Link can reconnect the original or extract a new linked file.
