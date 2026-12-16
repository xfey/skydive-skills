---
name: figma-recover-layer
title: "Version history, duplication and selective recovery"
description: "Name a checkpoint, browse autosaves and recover selected layers without reverting the whole file."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [version history, duplicate, restore, autosave]
sources:
  - title: "View a file's version history"
    url: "https://help.figma.com/hc/en-us/articles/360038006754-View-a-file-s-version-history"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Version history, duplication and selective recovery

Use an editable file. Drafts and Starter files normally show up to 30 days of history.

- Save a checkpoint of the current design with **Option+Cmd+S** (Windows **Ctrl+Alt+S**). Enter a title and description, then click **Save**.

- Click empty canvas and select **Show version history** from the file name menu. Expand an autosave group and select a timestamp to preview the file at that point. The same history opens from Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Show version history**.

- Use the version’s menu → **Duplicate** for an editable copy. Click **Open** in the notification to open it separately.

![Only the missing frame travels from a duplicate to the current file](./assets/recover-layer.svg)

- Copy the required layers with **Cmd+C** (Windows **Ctrl+C**). Return to the original file, exit history and press **Cmd+V** (Windows **Ctrl+V**) on the destination page.

- **Restore this version** applies a historical state to the entire file. The previous current state remains in version history. Deleted comments are not restored.
