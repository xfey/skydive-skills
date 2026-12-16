---
name: gws-sharing-controls
title: "Download, print, copy and resharing controls"
description: "Limit specific file actions by role and decide whether editors can share the file onward."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Drive", "Download", "Copy", "Print"]
sources:
  - title: "Share and manage access to files and folders in Google Drive"
    url: "https://support.google.com/drive/answer/2494886?hl=en"
  - title: "Stop, limit or change sharing"
    url: "https://support.google.com/drive/answer/2494893?hl=en"
---

# Download, print, copy and resharing controls

**Drive → select file → Share → Settings (gear)**

- Open the file’s sharing settings as its owner. These controls are separate from the **General access** audience picker.

- Under the download, copy and print controls, clear **Commenters and viewers** to remove those actions for read-only and comment access.

- Where **Editors** is listed separately, clear it to apply the available restrictions to editors too. Review the roles shown for this file and account.

![General access → Who can open · Download controls → Who can export · Editor sharing → Who can grant access](./assets/diagram.svg)

- Clear **Allow editors to change permissions and share** to keep editors from altering the sharing list. This control has a different effect from hiding download actions.

- Return to **Share** and inspect parent folder access. Permissions inherited from a shared folder can still allow broader access.

- These switches limit Drive actions. They cannot revoke copies already downloaded or prevent a reader from photographing the screen.
