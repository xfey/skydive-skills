---
name: acrobat-advanced-search
title: "Full search across folders and PDF indexes"
description: "Scope advanced queries, export matches and distinguish embedded indexes from a catalog."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Advanced Search", "Boolean Query", "Embedded index", "PDX"]
sources:
  - title: "Searching in PDFs"
    url: "https://helpx.adobe.com/acrobat/using/searching-pdfs.html"
  - title: "Creating PDF indexes"
    url: "https://helpx.adobe.com/acrobat/using/creating-pdf-indexes.html"
---

# Full search across folders and PDF indexes

Scope advanced queries, export matches and distinguish embedded indexes from a catalog.

1. Press `⇧⌘F` (Windows `Ctrl+Shift+F`) for **Advanced Search**. Choose **All PDF Documents in > Browse for Location** for a folder. `⌘F` (Windows `Ctrl+F`) starts a current-document find.

2. Use **Show More Options** to match an exact phrase, all words or a Boolean query such as `(alpha OR beta) AND gamma` across files. Include comments or bookmarks as needed. Save results to PDF or CSV from the results list.

![Current PDF → Embedded index · Folder → All PDFs · Catalog → PDX + index files](./assets/advanced-search.svg)

3. For one long file use `All tools > Add search index > Manage embedded index > Embed Index`. Save the PDF. The index travels in copies. Return to **Update Index** after text changes.

4. For a collection choose **Full text index with catalog > New Index**, add directories, exclude subfolders and **Build**. In Search use **Look In > Select Index** and add the PDX. Keep its companion files and relative paths together.
