---
name: obsidian-attachment-paths
title: "Attachment folders and local file embeds"
description: "Route pasted or dropped files to the vault root, one shared folder or a folder relative to the note."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Default location for new attachments", "Attachment folder path", "Subfolder name"]
sources:
  - title: "Obsidian Help · Attachments"
    url: "https://help.obsidian.md/attachments"
  - title: "Obsidian Help · Embed files"
    url: "https://help.obsidian.md/embeds"
  - title: "Obsidian Help · Settings"
    url: "https://help.obsidian.md/settings"
---

# Attachment folders and local file embeds

The attachment policy determines where new files land. A note’s embed stores a reference to the resulting file.

1. Open `Settings > Files and links > Default location for new attachments`. Select **Vault folder** for the root or **In the folder specified below** and fill **Attachment folder path** for one shared location.

2. Choose **Same folder as current file** to put files beside each note. For a separate directory choose **In subfolder under current folder** and set **Subfolder name**. Obsidian creates it when needed.

![Destination of an image pasted into A/Note.md](./assets/attachment-paths.svg)

3. Paste an image or drag a file from the system into the editor to import it. For an existing vault file type `![[` and select it to reuse the original.

4. Changing the location leaves existing files in place. Use **Download attachments for current file** from `⌘P` (`Ctrl+P`) to bring externally linked images into the vault.
