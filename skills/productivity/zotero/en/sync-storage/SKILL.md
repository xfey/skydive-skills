---
name: zotero-sync-storage
title: "Data sync, file downloads and storage scope"
description: "Set up an account, choose libraries and control whether files arrive at sync time or on first use."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Set Up Syncing", "File Syncing", "Zotero Storage"]
sources:
  - title: "Zotero · Zotero Settings"
    url: "https://www.zotero.org/support/preferences"
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
  - title: "Zotero · Syncing"
    url: "https://www.zotero.org/support/sync"
  - title: "Zotero · Sync"
    url: "https://www.zotero.org/support/preferences/sync"
  - title: "Zotero 8 · en-US · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/preferences.dtd"
---

# Data sync, file downloads and storage scope

Open **Zotero > Settings…** on macOS (**Edit > Settings…** on Windows/Linux), select **Sync**, enter the Zotero account credentials and choose **Set Up Syncing**.

1. Use **Choose Libraries…** to review which libraries participate. **Sync automatically** sends and receives changes. Use the circular arrow or `⇧⌘Y` (`Ctrl+Shift+Y`) to sync manually.

2. Data sync includes metadata, collections, tags, notes and Zotero annotations. **Sync full-text content** shares extracted search text separately from the actual documents.

![Metadata + notes → Data sync · Stored attachments → File sync · Linked originals → External storage](./assets/sync-storage.svg)

3. Under **File Syncing**, choose Zotero Storage or WebDAV for the personal library. Group attachments have a separate Zotero Storage switch. Linked local files are excluded.

4. Set **Download files** to **at sync time** for offline access or **as needed** to save disk space. A visible item can have a remote-only file. Deletions also propagate, so retain a separate backup.
