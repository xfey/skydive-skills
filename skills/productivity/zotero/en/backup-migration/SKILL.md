---
name: zotero-backup-migration
title: "Clean data directory backups and migration"
description: "Copy a closed library with its database and stored attachments and reconnect external files on a new computer."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Data Directory Location", "zotero.sqlite", "storage"]
sources:
  - title: "Zotero · The Zotero Data Directory"
    url: "https://www.zotero.org/support/zotero_data"
  - title: "Zotero · How can I move my Zotero library to a different computer?"
    url: "https://www.zotero.org/support/kb/transferring_a_library"
  - title: "Zotero 8 · en-US · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/preferences.dtd"
---

# Clean data directory backups and migration

In **Settings > Advanced > Files and Folders > Data Directory Location**, click **Show Data Directory**. Identify the active folder containing `zotero.sqlite` and `storage/`.

1. If attachments download as needed, switch **Sync > Download files** to **at sync time** and finish syncing before a full offline backup. Back up linked files from their separate paths.

2. Quit Zotero completely. Copy the entire data directory to a dated backup. The SQLite database holds records and annotations. Its automatic `.bak` files alone cannot restore stored PDFs.

![zotero.sqlite → Records + annotations · storage/ → Local stored files · External links → Separate backup](./assets/backup-migration.svg)

3. For migration, quit Zotero on both computers. Preserve any existing destination folder separately. Place a copy of the complete source directory at the target data path without merging databases or nesting another Zotero folder.

4. Open the copy, confirm collections and a local PDF, then remap **Linked Attachment Base Directory** if needed. Keep the live database outside cloud-sync folders. Export and reimport can change item identities and break citation links.
