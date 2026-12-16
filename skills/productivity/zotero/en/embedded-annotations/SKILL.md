---
name: zotero-embedded-annotations
title: "Import embedded annotations and export marked PDFs"
description: "Move locked marks into Zotero or share a PDF copy with database annotations embedded."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Import Annotations", "Export PDF", "Show File"]
sources:
  - title: "Zotero · Why does Zotero store PDF annotations in its database instead of in the PDF file?"
    url: "https://www.zotero.org/support/kb/annotations_in_database"
  - title: "Zotero · Zotero PDF Reader and Note Editor"
    url: "https://www.zotero.org/support/pdf_reader"
  - title: "Zotero 8 · en-US · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.properties"
---

# Import embedded annotations and export marked PDFs

Open a PDF in Zotero. A lock on an annotation indicates an embedded mark that the reader treats as read-only. You can still quote it in a note.

1. For editable marks choose **File > Import Annotations…** in the reader. This transfers supported annotations to the database and removes them from the PDF to avoid duplicates. Keep a copy first if the embedded originals matter.

2. New Zotero annotations sync as data. An external PDF viewer opening the underlying file cannot see marks held only in Zotero.

![Locked PDF marks → Import Annotations · Database marks → Export PDF · Underlying file → Show File](./assets/embedded-annotations.svg)

3. For a marked copy select the PDF in the library and use **File > Export PDF…**, or use **File > Save As…** in the reader. Include annotations in the output.

4. To copy the underlying file, right-click the attachment and choose **Show File**, then copy it in the file manager. Any marks already embedded in that file remain.
