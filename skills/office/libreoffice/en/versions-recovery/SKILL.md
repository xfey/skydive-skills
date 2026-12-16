---
name: libreoffice-versions-recovery
title: "Versions, backups and AutoRecovery"
description: "Distinguish internal snapshots, the previous save and crash recovery data."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice", "Versions", "Backup", "AutoRecovery"]
sources:
  - title: "Versions"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/01190000.html"
  - title: "Saving Documents Automatically"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/guide/doc_autosave.html"
---

# Versions, backups and AutoRecovery

Choose `File > Versions` in an OpenDocument file to manage snapshots stored inside the document.

1. Save a new version with a comment. Open an older entry to inspect it or compare it with the current document where supported.

2. **Save As** omits embedded version history from the copy. Retain the original to keep those snapshots.

![Versions · Backup · AutoRecovery](./assets/versions-recovery.svg)

3. Open `LibreOffice > Preferences` (`Tools > Options`), then `Load/Save > General`. **Always create backup copy** retains the preceding save as a `.bak` file that later saves can replace.

4. The AutoRecovery interval controls periodic recovery data for interrupted sessions. It provides no browsable sequence of saved revisions.
