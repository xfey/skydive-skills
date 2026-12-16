---
name: obsidian-web-clipper
title: "Web Clipper capture, template fields and vault routing"
description: "Capture a selection or article, map site metadata into notes and download linked images for offline use."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Web Clipper", "Markdown", "Download attachments for current file"]
sources:
  - title: "Obsidian Help · Clip web pages"
    url: "https://help.obsidian.md/web-clipper/capture"
  - title: "Obsidian Help · Templates"
    url: "https://help.obsidian.md/web-clipper/templates"
  - title: "Obsidian Help · Variables"
    url: "https://help.obsidian.md/web-clipper/variables"
  - title: "Obsidian Web Clipper"
    url: "https://obsidian.md/clipper"
---

# Web Clipper capture, template fields and vault routing

Obsidian Web Clipper is a separate official browser extension. Its templates run in the browser before content reaches the desktop vault.

1. Install the extension from Obsidian’s Web Clipper page. Select text for a fragment or leave the page unselected for article extraction. Open the extension with `⇧⌘O` (`Ctrl+Shift+O`) where supported.

2. Open the extension settings and choose **New template**. Use `{{title}}` for the name, `{{url}}` in a source property and `{{content}}` for the article, selection or highlights.

![Mapping browser data into a note](./assets/web-clipper.svg)

3. Choose new-note creation or insertion at the top or bottom of an existing note. Daily destinations require `Settings > Core plugins > Daily notes`. Check the vault and folder in the bottom bar and click **Add to Obsidian**.

4. Images initially retain remote URLs. In the saved note run **Download attachments for current file** with `⌘P` (`Ctrl+P`) to fetch local copies.
