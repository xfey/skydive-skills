---
name: zotero-filename-templates
title: "Automatic file renaming and filename templates"
description: "Build filenames from creators, year and title with conditional separators and length limits."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Filename Template", "firstCreator", "truncate"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · File Renaming"
    url: "https://www.zotero.org/support/file_renaming"
  - title: "Zotero · Why do attachments have names like “PDF” or “Accepted Version” instead of their filenames in the items list?"
    url: "https://www.zotero.org/support/kb/attachment_title_vs_filename"
  - title: "Zotero 8 · en-US · preferences.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/preferences.ftl"
---

# Automatic file renaming and filename templates

Open **Settings > General > Customize Filename Format…**. Edit **Filename Template** and inspect **Preview** with a representative parent item.

1. The default is `{{ firstCreator suffix=" - " }}{{ year suffix=" - " }}{{ title truncate="100" }}`. Keep variable names in English and omit the extension.

2. `{{ firstCreator }}` uses the creator summary. `{{ year }}` reads the parent date. A suffix only appears for a populated variable. Use `{{ title }}` for the full title.

![firstCreator → Chen -  · year → 2024 -  · title truncate="8" → Indexing](./assets/filename-templates.svg)

3. In 7, right-click an existing attachment after a metadata edit and use **Rename File from Parent Metadata**. In 8, **Automatically rename files** keeps eligible names in sync. For older attachments, preview bulk changes with **Rename Files…** or use **Rename File to Match Parent Item** beside one filename.

4. **Rename linked files** also changes external filenames. The attachment title in the list can remain “PDF” even after the filename changes.
