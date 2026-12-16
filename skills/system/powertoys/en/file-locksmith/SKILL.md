---
name: powertoys-file-locksmith
title: "Locate file locks with File Locksmith"
description: "Trace open handles across a folder and rescan after the owning app releases them."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["File Locksmith", "Locked files", "Processes"]
sources:
  - title: "File Locksmith · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/file-locksmith"
---

# Locate file locks with File Locksmith

Trace open handles across a folder and rescan after the owning app releases them.

1. Enable **PowerToys Settings > File Locksmith**. Select one or more files or folders in Explorer. A folder scan includes its descendants.

2. Right-click **Show more options > Unlock with File Locksmith**. Opening the utility lists processes that currently use the selection.

3. Expand each process to inspect the files it holds. Several processes can hold the same file, and one process may hold multiple paths.

![Selection — Folder tree → Expand — Process → files → Refresh — Reload](./assets/diagram.svg)

4. Use **Restart as administrator** if processes belonging to another user are absent from the initial scan.

5. Close the document in its owning app and select **Reload**. **End task** terminates the entire process, including any unsaved documents. Exited processes disappear automatically.
