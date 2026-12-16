---
name: macos-finder-package-contents
title: "Package contents and hidden extensions"
description: "Inspect an app bundle as a directory and separate filename display from the item’s type."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Show Package Contents", "App bundle", "Hide extension"]
sources:
  - title: "Show or hide filename extensions · Apple Support"
    url: "https://support.apple.com/guide/mac-help/show-or-hide-filename-extensions-on-mac-mchlp2304/26/mac/26"
  - title: "Use the Finder on Mac · Apple Support"
    url: "https://support.apple.com/guide/mac-help/organize-your-files-in-the-finder-mchlp2605/mac"
---

# Package contents and hidden extensions

Inspect an app bundle as a directory and separate filename display from the item’s type.

1. Control-click an application in Finder and choose **Show Package Contents**. This opens the directory behind a package that normally appears as a single item.

2. The command also appears for recognized `.bundle` items and some document packages. An ordinary single file such as a ZIP has a different structure.

3. In a typical `.app` open `Contents`. Select `Info.plist` for bundle metadata or browse `Resources` for icons and localized `.lproj` folders. Package layouts vary.

![Example.app → Package · Contents → Info.plist · Contents › Resources → Icons · .lproj](./assets/diagram.svg)

4. Use Space to inspect a supported resource. Copy a resource out before editing. Changing bundled files can invalidate the app signature or break a document.

5. To check a suffix, select the outer item and open `⌘I > Name & Extension`. Clear **Hide extension** where available. Renaming a suffix cannot convert file data.

6. `Finder > Settings > Advanced > Show all filename extensions` overrides most per-file hiding choices. **Kind** in Get Info helps identify a package when its suffix stays hidden.
