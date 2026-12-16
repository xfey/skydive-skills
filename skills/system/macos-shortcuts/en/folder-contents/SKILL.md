---
name: macos-shortcuts-folder-contents
title: "File references and recursive folder contents"
description: "Select a fixed file or enumerate the contents of a supplied folder at runtime."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["File", "Get Contents of Folder", "Recursive"]
sources:
  - title: "Get actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/get-actions-apd5c2bd430f/7.0/mac/26"
  - title: "Input types · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/input-types-apd7644168e1/7.0/mac/26"
  - title: "Intro to Find and Filter actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/intro-to-find-and-filter-actions-apd3c845e881/7.0/mac/26"
---

# File references and recursive folder contents

Select a fixed file or enumerate the contents of a supplied folder at runtime.

1. In the action library search for **File**, add it and click its file parameter to choose a fixed item. Use **Select File** for a picker at runtime.

2. For a directory, add **Folder** or enable **Folders** in the receive action. A Finder folder selection passes the folder object itself.

3. Add **Get Contents of Folder** and click the folder parameter to choose that token. With **Recursive** off the listing is limited to the first level.

![Folder — Root → Get Contents of Folder — Recursive on → Files — Root + subfolders](./assets/diagram.svg)

4. Expand the card and enable **Recursive** to include items from subfolders. Identical filenames can now refer to different paths.

5. Pass the result to **Filter Files** or **Repeat with Each**. To inspect locations, click the file token and select its path property.
