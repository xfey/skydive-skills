---
name: zotero-attachment-storage
title: "Stored copies, file links and relative paths"
description: "Choose who manages the file, map a linked directory on each computer and convert links to stored copies."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Attach Link to File", "Linked Attachment Base Directory", "storage"]
sources:
  - title: "Zotero · Adding Files to your Zotero Library"
    url: "https://www.zotero.org/support/attaching_files"
  - title: "Zotero · Advanced"
    url: "https://www.zotero.org/support/preferences/advanced"
  - title: "Zotero 8 · en-US · standalone.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/standalone.dtd"
---

# Stored copies, file links and relative paths

Select a parent and open the paperclip **Add Attachment** menu. **Attach File…** copies into Zotero storage. **Attach Link to File…** keeps the original location.

1. Drop a file on an item to copy it. Hold `⌘⌥` (`Ctrl+Shift`) through the drop to link it. Drop on blank list space for a standalone attachment.

2. Under **Settings > Advanced > Files and Folders > Linked Attachment Base Directory**, use **Choose…** on each computer. Point to the local root of the same externally synchronized tree.

![Ordinary drop → storage/…/a.pdf · Modified drop → External file · Base + papers/a.pdf → Local path](./assets/attachment-storage.svg)

3. Paths underneath are relative to that root. Zotero syncs the link metadata only. Moving the file outside Zotero can break the link. Group libraries require stored files.

4. Select linked attachments and use **Tools > Manage Attachments > Convert Linked Files to Stored Files…**. Leave deletion of originals off to retain the external copies.
