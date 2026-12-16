---
name: raycast-file-filters
title: "Filter File Search and control indexing"
description: "Separate folder queries, name matches, document content and text recognized in screenshots."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["File Search", "Search Scopes", "Content Search", "Search Screenshots"]
sources:
  - title: "File Search · Raycast Manual"
    url: "https://manual.raycast.com/file-search"
  - title: "Screenshots · Raycast Manual"
    url: "https://manual.raycast.com/screenshots"
  - title: "macOS Changelog · Raycast"
    url: "https://www.raycast.com/changelog/macos"
---

# Filter File Search and control indexing

Separate folder queries, name matches, document content and text recognized in screenshots.

1. In **Search Files**, try `reports/` to find matching folders. When browsing a folder, `⇧⌘P` opens **Sort Folder By** for name, creation or modification date.

2. Open **Settings → File Search → Search Scopes**. Add the missing directory and allow access. Enable **Index Network & Removable Drives** for mounted shares.

3. **Ignore Patterns** accepts comma-separated globs such as `*.log, build/**`. With **Use Ignore Files** on, check local `.gitignore` and `.rayignore` rules too.

![reports/ → Folders by name · Content Search → Text inside documents · Search Screenshots → OCR with text:invoice](./assets/diagram.svg)

4. Turn on **Include Hidden Files** for dotfiles. Inspect **Excluded Automatically** for a folder that changes too frequently.

5. Enable **Content Search** for text inside documents. If unavailable, check that Spotlight indexes these folders. Use `⌘K → Index Files` to rescan Raycast’s file list.

6. For image text use **Search Screenshots** with **Text Recognition** enabled. Combine `text:invoice` and `date:yesterday`, or use `name:invoice` for filenames.
