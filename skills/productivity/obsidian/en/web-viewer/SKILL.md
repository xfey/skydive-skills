---
name: obsidian-web-viewer
title: "Web viewer tabs, reading and saved pages"
description: "Route web links to desktop panes, simplify a page and save its content into a vault folder."
app: obsidian
app_name: "Obsidian"
app_version: "1.8+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Web viewer", "Open external links", "Reader view", "Save to vault"]
sources:
  - title: "Obsidian Help · Web viewer"
    url: "https://help.obsidian.md/plugins/web-viewer"
  - title: "Obsidian Help · Tabs"
    url: "https://help.obsidian.md/tabs"
  - title: "Obsidian Help · Canvas"
    url: "https://help.obsidian.md/plugins/canvas"
---

# Web viewer tabs, reading and saved pages

The desktop **Web viewer** core plugin opens websites in regular tabs, including pages from Canvas cards.

1. Enable `Settings > Core plugins > Web viewer`. Under `Settings > Web viewer` toggle **Open external links** for default handling. For one link use the context menu’s **Open link in web viewer** or **Open link in default browser**.

2. Use `⌘P` (`Ctrl+P`) and **Open web viewer**. Run **Focus address bar** to enter a URL or search. Drag the tab to a window edge to place it beside a note.

![Web page, simplified text and local copy](./assets/web-viewer.svg)

3. Click the glasses icon for **Reader view**. It extracts the main article and removes site navigation. Toggle again to return to the original page.

4. Set **Saved page folder** under `Settings > Web viewer`. In the web tab’s ⋯ menu choose **Save to vault** to create a local Markdown copy. Later web edits do not update the saved file.
