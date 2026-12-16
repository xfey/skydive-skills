---
name: macos-finder-icloud-downloads
title: "Keep Downloaded and Remove Download in iCloud Drive"
description: "Keep specific files available offline or release local storage while retaining the cloud copy."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["iCloud Status", "Download Now", "Keep Downloaded", "Remove Download"]
sources:
  - title: "Work with folders and files in iCloud Drive · Apple Support"
    url: "https://support.apple.com/guide/mac-help/work-with-folders-and-files-in-icloud-drive-mchl1a02d711/mac"
  - title: "Check your iCloud Drive file and folder status · Apple Support"
    url: "https://support.apple.com/guide/mac-help/check-icloud-drive-file-folder-status-mac-mchlc994344b/27/mac/27"
---

# Keep Downloaded and Remove Download in iCloud Drive

Keep specific files available offline or release local storage while retaining the cloud copy.

1. Open iCloud Drive with `⇧⌘I`. Switch to List (`⌘2`), then choose `View > Show View Options` (`⌘J`) and enable **iCloud Status**.

2. **In iCloud** means the item still needs downloading. Control-click and choose **Download Now** while online. Wait for **Downloaded** before going offline.

3. When **Optimize Mac Storage** is on, older downloads may be evicted as space runs low. Control-click a file or folder and choose **Keep Downloaded** to retain it locally.

![Download Now → Cloud + local · Keep Downloaded → Cloud + pinned local · Remove Download → Cloud only](./assets/diagram.svg)

4. Choose **Keep Downloaded** again to clear the checkmark. This allows future optimization. To free space now, use **Remove Download** on a synced item.

5. **Waiting to Upload** means the cloud copy is pending. A pie chart shows transfer progress. **Out of Space** refers to iCloud capacity, which removing local downloads cannot increase.

6. Remove Download leaves the entry in iCloud Drive for later download. Moving the item out of iCloud Drive or trashing it can remove it from iCloud across devices.
