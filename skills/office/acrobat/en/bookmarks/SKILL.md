---
name: acrobat-bookmarks
title: "Bookmark hierarchy, destinations and inherited zoom"
description: "Generate bookmarks from tags and control the view and actions attached to each entry."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Bookmarks", "Set Bookmark Destination", "Inherit Zoom", "Actions"]
sources:
  - title: "Page thumbnails and bookmarks in PDFs"
    url: "https://helpx.adobe.com/acrobat/using/page-thumbnails-bookmarks-pdfs.html"
  - title: "Add actions to PDF elements"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/apply-pdf-actions/add-actions.html"
---

# Bookmark hierarchy, destinations and inherited zoom

Generate bookmarks from tags and control the view and actions attached to each entry.

1. In the **Bookmarks** side panel choose `Options > New Bookmarks From Structure`. Select heading structure elements such as H1 and H2. This needs a tagged PDF. For one entry select text and use `⌘B` (Windows `Ctrl+B`).

2. Drag the bookmark icon onto a parent to nest it. Drop at the insertion line between entries for siblings. Watch indentation as you drag. Moving a bookmark leaves the page sequence intact.

![H1 → 1   Overview · H2 → 1.1   Scope · H2 → 1.2   Terms](./assets/bookmarks.svg)

3. Select the entry, navigate to the desired page, pan and set magnification. Choose **Options > Set Bookmark Destination** and confirm. Changing the label alone leaves the old target active.

4. Choose **Set Default Bookmark Zoom Level > Inherit Zoom** to preserve the reader’s magnification on new jumps. For existing entries open **Properties > Actions**, edit the page action or choose **Select Action > Add**. Use **Up** and **Down** to order the actions.
