---
name: macos-finder-compound-criteria
title: "Nested Any, All and None criteria"
description: "Build a Finder query that accepts alternative file types while enforcing common restrictions."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Boolean search", "Any", "All", "None"]
sources:
  - title: "Narrow your search results in Finder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/narrow-search-results-in-finder-mh15155/mac"
  - title: "Create or change a Smart Folder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/create-or-change-a-smart-folder-on-mac-mchlp2804/mac"
---

# Nested Any, All and None criteria

Build a Finder query that accepts alternative file types while enforcing common restrictions.

1. Press `⌘F` and click **+** below the search field if there is no criterion yet. Ordinary rows at the same top level must all match.

2. Hold `⌥` over a criterion’s **+**. Click the **More** (…) button that replaces it to create a Boolean group. The indentation shows which rows it controls.

3. Set the group to **Any**. Add two indented **Kind** rows for PDF and Image. A file passes if either row matches.

![All → Both groups must pass · Any → PDF or image · None → Exclude draft and temp](./assets/diagram.svg)

4. Use **All** to require every child rule. Keep shared limits such as a creation date outside the Any group so they apply to both file types.

5. At the same level as Any, add a **None** group with two **Name contains** rows, `draft` and `temp`. A match on either row rejects the file.

6. Use **−** to remove a misplaced rule. Two different Kind rows joined by All can yield no matches. Put those alternatives under Any before clicking **Save**.
