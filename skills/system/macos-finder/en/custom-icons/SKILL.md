---
name: macos-finder-custom-icons
title: "Paste and reset custom folder icons"
description: "Target the small icon in Get Info and distinguish pasted artwork from folder colors and symbols."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Custom icon", "Get Info", "Customize Folder"]
sources:
  - title: "Customize the look of folders and files · Apple Support"
    url: "https://support.apple.com/guide/mac-help/customize-folders-files-mac-mchlp2313/26/mac/26"
  - title: "Get file, folder, and disk information · Apple Support"
    url: "https://support.apple.com/guide/mac-help/get-file-folder-and-disk-information-on-mac-mchlp1774/mac"
---

# Paste and reset custom folder icons

Target the small icon in Get Info and distinguish pasted artwork from folder colors and symbols.

1. Open an image in Preview and use `Edit > Select All` (`⌘A`), then `Edit > Copy` (`⌘C`). This puts image data on the clipboard. Copying the file in Finder can yield a generic file icon.

2. Select the target folder or file in Finder. Choose `File > Get Info` (`⌘I`) and click the **small icon at the top** beside the name.

3. Choose `Edit > Paste` (`⌘V`). If Paste is dimmed, reselect the small icon. The large artwork under Preview is display-only.

![Preview → ⌘A   →   ⌘C · Small Info icon → ⌘V   →   Apply · Small Info icon → ⌘X   →   Restore](./assets/diagram.svg)

4. To reuse another item’s icon, select the small icon in that item’s Info window and copy it. Paste onto the target’s small icon.

5. To restore the original, select the custom icon at the top and choose `Edit > Cut` (`⌘X`). The folder and its contents remain in place.

6. On macOS Tahoe 26, `Action > Customize Folder` also offers colors, symbols and emoji for eligible folders. Built-in folders such as Applications have restrictions.
