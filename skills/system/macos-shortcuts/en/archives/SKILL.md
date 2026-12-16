---
name: macos-shortcuts-archives
title: "Make Archive and Extract Archive"
description: "Control archive membership and choose where expanded items are saved."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["File list", "Make Archive", "Extract Archive"]
sources:
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Share actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/share-actions-apdaf74d75a5/7.0/mac/26"
  - title: "Use Repeat actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-repeat-actions-apdc11deb2c1/7.0/mac/26"
---

# Make Archive and Extract Archive

Control archive membership and choose where expanded items are saved.

1. Search for **Make Archive** in the action library. Bind its input to a file list for one archive containing all selected items.

2. Choose **ZIP** in the format pop-up and expand the action to edit the archive name. Use **Save File** to keep the returned archive.

3. For one archive per source put **Make Archive** inside **Repeat with Each**, select **Repeat Item** and vary the name on each pass.

![File list — A + B → Make Archive — One ZIP → Extract Archive — A + B](./assets/diagram.svg)

4. For unpacking, feed the archive file directly to **Extract Archive**. A pathname typed in **Text** needs resolving to a file first.

5. Inspect the expanded items in **Quick Look**, then pass them to **Save File** with the intended destination. Check duplicate names before enabling overwrites.
