---
name: zotero-group-libraries
title: "Group membership, roles and file permissions"
description: "Select group visibility, separate library editing from file access and identify whose quota is used."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["New Group", "Library Editing", "File Editing"]
sources:
  - title: "Zotero 7.0.30 · Desktop menus"
    url: "https://github.com/zotero/zotero/blob/7.0.30/chrome/content/zotero/zoteroPane.xhtml"
  - title: "Zotero 8.0 · Desktop menus"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/content/zotero/zoteroPane.xhtml"
  - title: "Zotero · Zotero Groups"
    url: "https://www.zotero.org/support/groups"
  - title: "Zotero · Syncing"
    url: "https://www.zotero.org/support/sync"
  - title: "Zotero 8 · en-US · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.dtd"
---

# Group membership, roles and file permissions

In 8 use **File > New Group…**. In 7 use **File > New Library > New Group…**. Finish on zotero.org. After sync, the group appears separately from **My Library**. Dragging an item across libraries creates an independent copy.

1. **Public, Open Membership** allows immediate joining and excludes file sharing. **Public, Closed Membership** has a public page but requires invitation or approval. **Private** groups stay out of public search.

2. On the group website open **Library Settings**. Set **Library Reading** for visibility, **Library Editing** for record changes and **File Editing** separately for permitted file operations.

![Public · open → No file sharing · Public · closed → Optional files · Private → Members only](./assets/group-libraries.svg)

3. Members follow those permissions. Administrators manage memberships, roles and settings. The owner can additionally transfer ownership or delete the group.

4. Shared attachments use the owner’s Zotero Storage quota. Use stored copies in a file-enabled group. Neither personal WebDAV storage nor linked file paths supply group attachments.
