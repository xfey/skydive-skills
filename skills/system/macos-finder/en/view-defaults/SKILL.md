---
name: macos-finder-view-defaults
title: "View defaults and folder size totals"
description: "Control which folders inherit a layout and calculate directory sizes in List view."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Show View Options", "Use as Defaults", "Calculate all sizes"]
sources:
  - title: "Change how folders are displayed · Apple Support"
    url: "https://support.apple.com/guide/mac-help/change-folders-displayed-finder-mac-mchldaafb302/26/mac/26"
  - title: "Get file, folder, and disk information · Apple Support"
    url: "https://support.apple.com/guide/mac-help/get-file-folder-and-disk-information-on-mac-mchlp1774/mac"
---

# View defaults and folder size totals

Control which folders inherit a layout and calculate directory sizes in List view.

1. `View > Show View Options` (`⌘J`) acts on the front folder and current view. Switch to List with `⌘2` before setting up size totals.

2. Show **Size** and enable **Calculate all sizes**. Folder rows fill in as Finder counts their contents. A dash can mean the calculation is pending.

3. Sort by **Size** after totals appear. Disable calculation on slow shares or deep trees if browsing becomes sluggish.

![Always open → This folder · Browse in → Descendants · Use as Defaults → Same view elsewhere](./assets/diagram.svg)

4. **Always open in list view** fixes this folder’s opening view. **Browse in list view** extends that choice as you navigate into subfolders.

5. If one child opens differently, press `⌘J` there and clear its own **Always open** and **Browse** overrides. Leave the parent’s settings enabled.

6. **Use as Defaults** sets the layout for other folders using this view. Individual overrides can persist. Column view has no such button.
