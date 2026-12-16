---
name: powertoys-newplus-templates
title: "Build New+ templates with dynamic filenames"
description: "Copy reusable folder trees and expand date, parent-folder and environment variables."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["New+", "Templates", "Filename variables"]
sources:
  - title: "New+ · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/newplus"
---

# Build New+ templates with dynamic filenames

Copy reusable folder trees and expand date, parent-folder and environment variables.

1. Enable **PowerToys Settings > New+**. In Explorer right-click a folder and choose **New+ > Open templates**. Add files, shortcuts or complete folders.

2. Change **Templates location** to switch libraries. Folders sort first. Hide leading digits, spaces and dots to keep numeric sort prefixes out of menu labels.

3. Enable **Replace variables in template filename**. `$YYYY-$MM-$DD` supplies a date. Lowercase `$mm` means minutes. `%USERNAME%` expands an environment variable.

![Library — Open templates → Filename — $YYYY-$MM-$DD → Create — New+ → Rename](./assets/diagram.svg)

4. Use `$PARENT_FOLDER_NAME` only within template subfolders. Invalid filename characters in expanded values become spaces.

5. Right-click the destination folder, choose **New+** and select the template. Explorer selects the copy for immediate renaming. The template stays in the library.
