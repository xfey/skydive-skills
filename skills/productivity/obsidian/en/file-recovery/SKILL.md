---
name: obsidian-file-recovery
title: "Local snapshot intervals, differences and restoration"
description: "Find earlier Markdown or Canvas contents, compare snapshots and recover a fragment or a whole file."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["File recovery", "Snapshot interval", "Snapshots", "Show changes"]
sources:
  - title: "Obsidian Help · File recovery"
    url: "https://help.obsidian.md/plugins/file-recovery"
  - title: "Obsidian Help · Version history"
    url: "https://help.obsidian.md/sync/version-history"
---

# Local snapshot intervals, differences and restoration

**File recovery** keeps device-local snapshots of changed `.md` and `.canvas` files. Sync version history is a separate service.

1. Enable `Settings > Core plugins > File recovery`. In its settings, **Snapshot interval** is the minimum gap in minutes and **History length** is retention in days. Defaults are 5 minutes and 7 days.

2. Open `Settings > File recovery > Snapshots > View`. Type the filename, choose a match and press `Enter`. Select the timestamp to inspect.

![Compare saved versions before choosing the recovery scope](./assets/file-recovery.svg)

3. Toggle **Show changes** to compare versions. For a fragment use **Copy to clipboard** and paste the relevant passage. **Restore** writes the selected version back to the file.

4. Snapshots are indexed by absolute path outside the vault. Look on the original device. Moving a vault outside the vault switcher can separate it from earlier history.
