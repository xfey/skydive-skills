---
name: macos-finder-hidden-system
title: "Reveal hidden files and search system locations"
description: "Distinguish Finder’s visibility toggle from Spotlight criteria for invisible and system files."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Hidden files", "System files", "File visibility"]
sources:
  - title: "Narrow your search results in Finder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/narrow-search-results-in-finder-mh15155/mac"
  - title: "Go directly to a specific folder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/go-directly-to-a-specific-folder-on-mac-mchlp1236/mac"
---

# Reveal hidden files and search system locations

Distinguish Finder’s visibility toggle from Spotlight criteria for invisible and system files.

1. In a Finder window press `⇧⌘.` to show hidden entries, including dotfiles. Repeat to hide them. The toggle preserves the files’ hidden attributes.

2. For a known location, use `Go > Go to Folder` (`⇧⌘G`) and enter `~/Library` or an absolute path. Hidden folders can still be addressed directly.

3. To include system files in search, press `⌘F` and choose a scope. Click **+**, then **Other** in the first attribute menu. Search for **System files**.

![⇧⌘. → Reveal in browser · System files → Are included · File visibility → Invisible items](./assets/diagram.svg)

4. Select **System files** and choose **are included**. Results can now include both system files and ordinary files.

5. In **Other**, search for **File invisible** or **File visibility** and add the visibility criterion. Select **Invisible items** to isolate hidden matches or **Visible or Invisible** to allow both. Check **In Menu** for frequently used attributes.

6. These criteria refine indexed results. If Spotlight excludes a directory, browse the known path with `⇧⌘.` enabled. Access permissions still apply.
