---
name: libreoffice-writer-master-documents
title: "Master documents and linked subdocuments"
description: "Assemble ODT files in an ODM and update shared indexes and styles."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Master Document", "Subdocuments", "ODM"]
sources:
  - title: "Master Documents and Subdocuments"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/globaldoc.html"
  - title: "Working with Master Documents and Subdocuments"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/globaldoc_howtos.html"
---

# Master documents and linked subdocuments

Choose `File > New > Master Document` and save as `.odm`. Press `F5` for the Navigator, which manages links and text blocks.

1. Use the Navigator’s `Insert > File` to add each `.odt` before the selected item. Drag entries to change reading order.

2. Double-click a subdocument to edit its source. Removing a Navigator entry removes the link and leaves the file on disk.

![Subdocuments · Master · Update](./assets/writer-master-documents.svg)

3. Master definitions take precedence for same-named styles. Base the files on a common template to minimize differences when opened separately.

4. Insert a text block or a global index between entries. Update links before updating the index so page numbers reflect the assembled layout.
