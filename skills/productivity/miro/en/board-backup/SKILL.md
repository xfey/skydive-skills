---
name: miro-board-backup
title: "Download and restore an RTB board backup"
description: "Archive an editable board file locally and recreate it as a new board in a destination team."
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Board backup", "Board content", "RTB archive", "Restored board"]
sources:
  - title: "How to save board backup"
    url: "https://help.miro.com/hc/en-us/articles/360017572774-How-to-save-board-backup"
  - title: "Board history: versions"
    url: "https://help.miro.com/hc/en-us/articles/360021668819-Board-history-versions"
---

# Download and restore an RTB board backup

Archive an editable board file locally and recreate it as a new board in a destination team.

1. Choose `Main menu → Board → Export → Download board backup`. On the dashboard use the board tile’s `… → Download board backup` for the same archive.

2. On paid and Education plans, owners and co-owners can download the `.rtb` file. Enterprise Company Admins with Content Admin permissions also have backup access.

3. Downloads and in-app uploads each have a 1 GB limit. For a larger board, split the material across boards or use `Board → History → Versions` for online recovery.

![Board content · RTB archive · Restored board](./assets/diagram.svg)

4. Switch to the target team dashboard. Choose `Create New → Import → Import backup`, pick the `.rtb` file and confirm. Members of paid teams can import backups.

5. The imported board includes `Restored` in its title and can move to another Space in that team. The source board and its URL remain separate.
