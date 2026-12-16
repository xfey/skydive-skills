---
name: obsidian-link-mentions
title: "Backlinks, outgoing links and unlinked mentions"
description: "Inspect links in both directions, turn name matches into links and display incoming references below notes."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Backlinks", "Outgoing links", "Unlinked mentions", "Toggle backlinks in document"]
sources:
  - title: "Obsidian Help · Backlinks"
    url: "https://help.obsidian.md/plugins/backlinks"
  - title: "Obsidian Help · Outgoing links"
    url: "https://help.obsidian.md/plugins/outgoing-links"
  - title: "Obsidian Help · Aliases"
    url: "https://help.obsidian.md/aliases"
---

# Backlinks, outgoing links and unlinked mentions

For `A → B`, A lists an outgoing link and B receives a backlink. Each panel also detects plain-text mentions.

1. Enable **Backlinks** and **Outgoing links** under `Settings > Core plugins`. Press `⌘P` (`Ctrl+P`) for **Show backlinks** or **Show outgoing links**.

2. In **Backlinks**, expand **Linked mentions** to inspect sources. **Unlinked mentions** finds the current name or alias elsewhere. Hover a match and choose **Link** to edit the source.

![One reference viewed from its two ends](./assets/link-mentions.svg)

3. In **Outgoing links**, **Links** lists destinations. **Unlinked mentions** scans the active note for other file names and aliases. Hover a candidate to check the path before linking.

4. Use **Show search filter** to narrow backlinks. Run **Toggle backlinks in document** for the active note or enable **Show backlinks at the bottom of notes** under `Settings > Backlinks` for new tabs.
