---
name: final-cut-pro-library-storage
title: "Library storage, consolidation and database backups"
description: "Move external media into managed storage and distinguish cache files from backups."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Library Properties", "Consolidate", "cache"]
sources:
  - title: "Apple · Set storage locations"
    url: "https://support.apple.com/guide/final-cut-pro/set-storage-locations-ver7db6ffe77/mac"
  - title: "Apple · Consolidate projects and libraries"
    url: "https://support.apple.com/guide/final-cut-pro/consolidate-projects-and-libraries-ver9c7660349/mac"
  - title: "Apple · Restore a library"
    url: "https://support.apple.com/guide/final-cut-pro/restore-a-library-ver85d95b8a9/mac"
---

# Library storage, consolidation and database backups

Changing a storage location sets a destination. Existing external originals can still point to the old disk.

1. Select a library and press **⌃⌘J**. Under `Storage Locations` click `Modify Settings`. Set Media to `In Library` or choose a folder on a media disk.

2. Set Cache separately for renders, analysis data, thumbnails and waveforms. Place Backups on a different volume from the working library.

![Library properties · Storage locations / Media · originals / Cache · renders / Backups · database](./assets/diagram.svg)

3. Under Media click `Consolidate`. Include optimized or proxy media when a second system needs those files. Originals alone allow transcoding later.

4. Select a browser clip and press **⇧⌘R** to reveal its actual file in Finder. Check the source disk for externally linked clips before taking it offline.

5. Use `File > Open Library > From Backup` to open a dated database. Automatic backups contain edits and metadata. Keep separate copies of the media.
