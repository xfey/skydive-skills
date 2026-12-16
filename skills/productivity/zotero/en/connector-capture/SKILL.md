---
name: zotero-connector-capture
title: "Connector translators, multiple results and snapshots"
description: "Choose a site translator, capture selected results and distinguish a web snapshot from a publisher PDF."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Zotero Connector", "Translator", "Web Page", "Snapshot"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · Adding Items to Zotero"
    url: "https://www.zotero.org/support/adding_items_to_zotero"
  - title: "Zotero · Adding Files to your Zotero Library"
    url: "https://www.zotero.org/support/attaching_files"
  - title: "Zotero 8 · en-US · connector.json"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/connector.json"
---

# Connector translators, multiple results and snapshots

On the article’s landing page, hover over **Save to Zotero** in the browser toolbar. The icon indicates the detected item type and the tooltip identifies the translator.

1. Click once to capture the record and available attachments. Expand the save popup to change the target collection or add tags. In 8 the popup suggests existing tags and accepts a note.

2. A folder icon indicates multiple results. Click it, tick the desired records and confirm. Opening one result first can expose richer metadata and a PDF link.

![Article page → Metadata + PDF · Results folder → Select several · Web page → Offline snapshot](./assets/connector-capture.svg)

3. Right-click the save button (page background in Safari) to see alternate translators. Choose a site-specific entry if the default yields only a page title.

4. The web page option with a snapshot saves an offline rendering. The option without one keeps a web record and URL. Saving a raw PDF instead triggers metadata retrieval.
