---
name: lightroom-classic-catalog-backup
title: "Catalog backup, integrity testing and restoration"
description: "Catalog backups preserve database records and edits, while originals and exports need separate copies."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Catalog Settings", "Backup", "Integrity", "lrcat-data"]
sources:
  - title: "How to back up catalogs in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/manage-catalogs-and-files/back-catalog.html"
  - title: "How to create and manage catalogs in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/manage-catalogs-and-files/create-catalogs.html"
  - title: "How do I restore a Lightroom backup? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/how-do-i-restore-a-lightroom-backup/"
---

# Catalog backup, integrity testing and restoration

**Lightroom Classic > Catalog Settings** (Windows **Edit > Catalog Settings**) shows the open database under **General > Location > Show**. Note its name and folder.

1. Under **Backups**, set **Back up catalog** to the next exit or a recurring interval. Quit Lightroom Classic to trigger the scheduled dialog.
2. Choose a folder on another drive. Enable **Test integrity before backing up** and **Optimize catalog after backing up**, then click **Back Up**.

![Backup ZIP · .lrcat · .lrcat-data](./assets/controls.svg)

3. For recovery, extract a dated ZIP to a separate folder. Keep the matching **.lrcat-data** alongside **.lrcat** when present. It holds data needed by AI edits.
4. Choose **File > Open Catalog** and select the recovered **.lrcat**. Confirm the path and latest edits before replacing any working copy. Reconnect the photo drive for original files.
