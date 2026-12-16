---
name: macos-preview-version-history
title: "Autosave, file locking and restoring a copy"
description: "Recover earlier content while keeping the current revision intact."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Duplicate", "Locked", "Browse All Versions", "Restore a Copy"]
sources:
  - title: "Revert changes to PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/revert-changes-to-pdfs-and-images-prvwf4697c5a/mac"
  - title: "Save files · Apple Support"
    url: "https://support.apple.com/guide/preview/save-files-prvw0b1e8d9e/mac"
  - title: "Lock PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/lock-pdfs-and-images-prvw35875/mac"
---

# Autosave, file locking and restoring a copy

Recover earlier content while keeping the current revision intact.

1. Preview saves changes as you work. Use `File > Duplicate` before edits that should leave the original unchanged. Hold `⌥` in the File menu for **Save As**.

2. Click the arrow beside the title and select **Locked** to prevent accidental changes. A file lock allows duplication and provides no password protection.

3. `File > Revert To` can offer the last saved or last opened state, depending on the file’s history. Choosing one replaces the current state.

![Current · v3  /  History · v1 to v3  /  ⌥ Restore · v1 copy](./assets/diagram.svg)

4. Choose `File > Revert To > Browse All Versions` for finer control. Use the arrows or click a tick on the right-hand timeline to find the desired snapshot.

5. Click **Restore** to roll back the current file. Hold `⌥` and click **Restore a Copy** to put the older contents in a separate document.

6. Click **Done** to exit without restoring. Only available snapshots appear, so the timeline may omit intermediate edits.
