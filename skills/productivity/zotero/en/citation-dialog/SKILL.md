---
name: zotero-citation-dialog
title: "Add and edit citations in Word and LibreOffice"
description: "Search with Quick Format, switch dialog modes and reopen a live citation at the cursor."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Add/Edit Citation", "Quick Format Citation", "Library Mode"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · Using the Zotero Word Plugin"
    url: "https://www.zotero.org/support/word_processor_plugin_usage"
  - title: "Zotero · Using the Zotero LibreOffice Plugin"
    url: "https://www.zotero.org/support/libreoffice_writer_plugin_usage"
  - title: "Zotero 8 · en-US · integration.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/integration.ftl"
---

# Add and edit citations in Word and LibreOffice

Place the cursor in Word’s document and use **Zotero > Add/Edit Citation**. In LibreOffice Writer use the equivalent Zotero toolbar button. Choose a document style at the first prompt.

1. In 7’s **Quick Format Citation** bar, type author, title words or year. Selected records and open documents appear as suggestions. Select a result with the arrow keys and press `Return` (`Enter`) to turn it into a bubble.

2. In 8 choose **List** for keyboard search or **Library** to browse collections. Set the default in **Settings > Cite > Citation Dialog Mode**. **Last Used** remembers your choice.

![Author + year → Search results · Return / Enter → Citation bubble · Return / Enter again → Document](./assets/citation-dialog.svg)

3. Click a bubble to set its locator. In list mode, with the search input empty, press `Return` (`Enter`) again to insert the assembled citation.

4. For revisions, click inside an existing citation before invoking **Add/Edit Citation** again. If the toolbar is missing, close the word processor and reinstall its integration from **Settings > Cite > Word Processors**.
