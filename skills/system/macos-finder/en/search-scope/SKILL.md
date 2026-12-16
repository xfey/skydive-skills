---
name: macos-finder-search-scope
title: "Finder search scope and defaults"
description: "Limit a query to the current folder tree or expand it to indexed locations on the Mac."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Find", "This Mac", "Search the Current Folder"]
sources:
  - title: "Change Finder settings · Apple Support"
    url: "https://support.apple.com/guide/mac-help/change-finder-settings-on-mac-mchlp2803/27/mac/27"
  - title: "Narrow your search results in Finder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/narrow-search-results-in-finder-mh15155/mac"
---

# Finder search scope and defaults

Limit a query to the current folder tree or expand it to indexed locations on the Mac.

1. Open the folder you want to search, then choose `File > Find` (`⌘F`). The Finder search bar and scope controls appear in that window.

2. Type a term and press Return. In the **Search** strip click the folder name to include that folder and its descendants, or **This Mac** to widen the search.

3. For a persistent choice go to `Finder > Settings > Advanced > When performing a search`.

![This Mac → Indexed locations · Folder name → Folder + descendants · Previous scope → Reuse the last choice](./assets/diagram.svg)

4. Choose **Search the Current Folder** for local searches or **Search This Mac** to start broadly. **Use the Previous Search Scope** carries the last scope choice forward.

5. Click **+** below the search field and choose **Name** to restrict a match to filenames. A bare term can also match indexed content.

6. Use `⌥⌘P` to locate a result in the Path Bar. Missing results on an excluded folder or network share can reflect Spotlight indexing limits even under This Mac.
