---
name: acrobat-insert-replace
title: "Insert pages or replace page content"
description: "Add new pages or keep existing bookmark and link targets while swapping text and images."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Organize pages", "Insert Pages", "Replace Pages"]
sources:
  - title: "Insert one PDF into another"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/combine-files/insert-pdfs.html"
  - title: "Replace pages in PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/organize-pages/replace-pages.html"
  - title: "Delete pages in PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/organize-pages/delete-pages.html"
---

# Insert pages or replace page content

Add new pages or keep existing bookmark and link targets while swapping text and images.

1. In `All tools > Organize pages > Insert > From file`, open the incoming PDF. Set **Location** before or after the first, last or specified page. Insertion shifts subsequent physical positions.

2. For a revision, select **Replace** in Organize pages. Choose the source. In **Replace Pages**, set **Original** to the destination range and **Replacement** to the first incoming page. Replacing 5–7 starting at 12 uses 12–14.

![Original → 1 · 2 · 3 · Insert before 2 → 1 · A · 2 · 3 · Replace 2 → 1 · A · 3](./assets/insert-replace.svg)

3. Replacement changes text and images while preserving the original page’s interactive elements. Existing link rectangles keep their coordinates. Move them if the new artwork shifts.

4. Deleting a thumbnail removes the page itself. Inserting at the same ordinal creates a fresh page and cannot reliably restore bookmarks targeting the deleted one.
