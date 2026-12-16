---
name: obsidian-sync-history
title: "Sync history, deleted files and configuration versions"
description: "Distinguish recent activity from restorable versions and recover synced files or configuration changes."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Show Sync history", "Open version history", "Deleted files", "Settings version history"]
sources:
  - title: "Obsidian Help · Version history"
    url: "https://help.obsidian.md/sync/version-history"
  - title: "Obsidian Help · File recovery"
    url: "https://help.obsidian.md/plugins/file-recovery"
  - title: "Obsidian Help · Set up Obsidian Sync"
    url: "https://help.obsidian.md/sync/setup"
---

# Sync history, deleted files and configuration versions

Sync history lists recent transfers. The selectable versions for each file live in separate history dialogs.

1. With an Obsidian Sync subscription, enable `Settings > Core plugins > Sync` and connect the remote vault. Press `⌘P` (`Ctrl+P`) and run **Show Sync history** to list synced notes and attachments.

2. Right-click a file and choose **Open version history**. Select a version on the left, review its content on the right and choose **Restore** to replace the current file.

![Where to look for each kind of history](./assets/sync-history.svg)

3. For deleted or renamed files use `Settings > Sync > Deleted files > View`. Select a file and version to restore it to its original location. **Bulk restore** accepts checkboxes or Shift-click without individual previews.

4. For settings use `Settings > Sync > Vault configuration sync > Settings version history`. Choose a configuration file, restore its version and restart Obsidian. Device-local snapshots remain under **File recovery**.
