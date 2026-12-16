---
name: zotero-note-transfer
title: "Insert Zotero notes into Word or LibreOffice"
description: "Choose between live citation fields through Add Note and formatted text through drag-and-drop."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Add Note", "Note Format", "Word", "LibreOffice"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · Zotero PDF Reader and Note Editor"
    url: "https://www.zotero.org/support/pdf_reader"
  - title: "Zotero · Export"
    url: "https://www.zotero.org/support/preferences/export"
  - title: "Zotero 8 · en-US · integration.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/integration.ftl"
---

# Insert Zotero notes into Word or LibreOffice

In Word’s Zotero tab or LibreOffice’s Zotero toolbar, place the cursor and choose **Add Note**. In the picker search for the note, select it and confirm.

1. Notes extracted from annotations contain citations by default. Keep those citations in the note so the integration can turn them into document citations at insertion.

2. Use **Refresh** after correcting a cited record in Zotero. The inserted prose is a copy. Later changes to the source note’s paragraphs do not rewrite the document.

![Add Note → Live citations · Drag note → Formatted copy · Edit source note → No text refresh](./assets/note-transfer.svg)

3. For ordinary formatted text, set **Settings > Export > Quick Copy > Note Format** to **Rich Text/HTML** and drag the note row into the document. This route creates no live citation fields.

4. Choose Markdown for a plain-text editor. If links back to Zotero are included, the recipient needs access to the referenced library and attachments.
