---
name: indesign-book-sync
title: "Book style sources, continuous numbering and PDF export"
description: "Coordinate separate INDD files through a book’s style source, document order and numbering rules."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Book", "INDB", "Synchronize Options", "Book Page Numbering Options"]
sources:
  - title: "Create and save book files"
    url: "https://helpx.adobe.com/indesign/desktop/create-and-organize-pages/create-and-manage-book-files/create-save-book-files.html"
  - title: "Synchronize book documents"
    url: "https://helpx.adobe.com/indesign/desktop/create-and-organize-pages/create-and-manage-book-files/sync-documents-books.html"
  - title: "Change page and chapter number formatting"
    url: "https://helpx.adobe.com/indesign/desktop/create-and-organize-pages/page-numbers-chapters-and-sections/change-number-formatting.html"
  - title: "Turn off automatic page numbering for books"
    url: "https://helpx.adobe.com/indesign/desktop/create-and-organize-pages/page-numbers-chapters-and-sections/manage-book-page-numbering.html"
  - title: "Print or export book files"
    url: "https://helpx.adobe.com/indesign/desktop/print/print-production-and-file-creation/print-or-export-book-files.html"
---

# Book style sources, continuous numbering and PDF export

An `.indb` file stores an ordered list of documents. Each `.indd` retains its own pages, definitions and links.

1. **Order.** Choose `File > New > Book` and save. Use + in the Book panel to add documents and drag rows to reorder. Click the box left of one document to designate the style source.

2. **Synchronize.** Choose **Synchronize Options** and include dependent character styles and swatches. Synchronize Book replaces matching definitions and adds missing ones. Limit to selected documents when needed. Parent synchronization can affect local overrides.

![Style source · One INDD supplies definitions · Book order · Continuous page ranges in one PDF](./assets/book-sync.svg)

3. **Pagination.** Set later documents to Automatic Page Numbering in `Layout > Numbering & Section Options`. Use Book Page Numbering Options for next page, next odd or next even starts. Run **Update Numbering > Update All Numbers** after reordering.

4. **Export.** Save open documents after synchronization. Deselect all rows for **Export Book to PDF**. Selecting rows changes the command to Export Selected Documents to PDF.
