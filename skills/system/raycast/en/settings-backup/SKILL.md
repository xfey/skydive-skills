---
name: raycast-settings-backup
title: "Export encrypted settings and restore selected data"
description: "Choose a portable backup, schedule recurring exports or recover only selected categories."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Export Settings & Data", "Import Settings & Data", "rayconfig", "Backup"]
sources:
  - title: "Import & Export · Raycast Manual"
    url: "https://manual.raycast.com/import-export"
  - title: "Cloud Sync · Raycast Manual"
    url: "https://manual.raycast.com/cloud-sync"
---

# Export encrypted settings and restore selected data

Choose a portable backup, schedule recurring exports or recover only selected categories.

1. Run **Export Settings & Data** to save a `.rayconfig`. Set an export passphrase of at least eight characters and keep it for import.

2. The v2 bundle includes **Settings, Aliases & Hotkeys**, Store extensions, layouts, Clipboard History and other data. Keep local script files separately.

3. For a single library, **Export Snippets** and **Export Quicklinks** produce unencrypted JSON files.

![.rayconfig → Encrypted backup · .json → Readable library · Import Settings & Data → Choose categories](./assets/diagram.svg)

4. For Pro scheduled backups, use **Settings → Advanced → Export**. Choose **Daily**, **Weekly** or **Monthly**, set the folder and ensure a valid passphrase is stored.

5. Run **Import Settings & Data**. Choose the file, enter its passphrase and select only the needed categories. Unchecked categories remain untouched.

6. **Restore Automatic Backup** overwrites selected data. **Import AI chats as copies** replaces chats and folders across the account, including synced devices.
