---
name: macos-finder-folder-paths
title: "Go to Folder and keyboard navigation"
description: "Jump to an absolute or home-relative path, then move through the hierarchy or retrace your route."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Go to Folder", "Enclosing Folder", "Tab completion"]
sources:
  - title: "Go directly to a specific folder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/go-directly-to-a-specific-folder-on-mac-mchlp1236/mac"
  - title: "Mac keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/102650"
---

# Go to Folder and keyboard navigation

Jump to an absolute or home-relative path, then move through the hierarchy or retrace your route.

1. `Go > Go to Folder` (`⇧⌘G`) accepts typed or pasted paths. Press Return to go to the highlighted match.

2. Start with `/` for the filesystem root or `~` for your home. Compare `/Library/Fonts` with `~/Library/Fonts` to reach shared or personal fonts.

3. Type `~/Doc` and press Tab to accept a suggested completion. Add a slash to continue down the path. Use ↑ and ↓ to choose among matches or recent paths.

![/ → Startup volume · ~ → Home folder · ~/Library → User Library](./assets/diagram.svg)

4. Hold `⌥` while opening **Go** to reveal **Library**, a direct route to `~/Library` even when hidden.

5. `Go > Enclosing Folder` (`⌘↑`) goes up one level. `File > Open` (`⌘↓`) enters the selected folder or launches the selected file.

6. Use `⌘[` and `⌘]` for Back and Forward. After a path jump, Back can take you to an unrelated folder in the same tab’s history.
