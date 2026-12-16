---
name: gws-link-permissions
title: "Restricted links, public links and file roles"
description: "Choose who can open a file, set a role and distinguish direct access from an inherited grant."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Drive", "Restricted", "Anyone with the link", "Roles"]
sources:
  - title: "Share and manage access to files and folders in Google Drive"
    url: "https://support.google.com/drive/answer/2494886?hl=en"
---

# Restricted links, public links and file roles

**Drive, Docs or Sheets → Share → General access**

- Choose **Restricted** to limit opening to people who already have access. **Copy link** copies the URL without adding anyone.

- To invite specific people, enter emails or a Google Group. Pick a role and choose whether to **Notify people**. Click **Send** or **Share**.

- **Viewer** reads. **Commenter** can comment and suggest edits in Docs. **Editor** changes the content and can usually reshare unless restricted.

![Role / Read / Comment / Edit · Viewer / ✓ / — / — · Commenter / ✓ / ✓ / — · Editor / ✓ / ✓ / ✓](./assets/diagram.svg)

- **Anyone with the link** permits access without sign-in. Choose the role beside that audience before copying the link. Administrators may restrict external sharing.

- Folder access flows to its contents. A file-level Viewer grant cannot downgrade an inherited Editor role. Change the parent permissions or use a limited-access folder.

- To close a link, return **General access** to **Restricted**. Check direct grants and groups separately under **People with access**.
