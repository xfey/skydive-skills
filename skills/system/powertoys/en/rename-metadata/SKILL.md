---
name: powertoys-rename-metadata
title: "Insert dates and photo metadata in PowerRename"
description: "Distinguish filesystem creation time from exposure time and camera fields."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["PowerRename", "EXIF", "XMP"]
sources:
  - title: "PowerRename · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/powerrename"
---

# Insert dates and photo metadata in PowerRename

Distinguish filesystem creation time from exposure time and camera fields.

1. In Explorer open **Rename with PowerRename**. Choose **Filename only**, enable regular expressions and **Match all occurrences**, and search for `^(.+)$`.

2. Use the **Replace with** tooltip to insert creation-time fields. `$YYYY-$MM-$DD_$1` keeps the original stem after the creation date.

3. For camera time choose the photo metadata option in the variable dropdown. Use `$DATE_TAKEN_YYYY` and `$DATE_TAKEN_MM` for capture year and month.

![File creation — $YYYY → Capture year — $DATE_TAKEN_YYYY → Camera — $CAMERA_MODEL](./assets/diagram.svg)

4. Case matters. `$DATE_TAKEN_mm` means minutes. Add `$CAMERA_MODEL`, `$ISO` or `$WIDTH` for camera model, sensitivity or pixel width.

5. Check the preview for files without EXIF or XMP. Retaining `$1` helps distinguish photos sharing the same metadata.
