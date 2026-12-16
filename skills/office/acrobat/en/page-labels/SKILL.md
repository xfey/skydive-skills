---
name: acrobat-page-labels
title: "Logical page labels and section restarts"
description: "Map thumbnail positions to Roman numerals, Arabic numbers and chapter prefixes."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Page labels", "Roman numerals", "Page numbers"]
sources:
  - title: "Renumber pages in PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/organize-pages/renumber-pages.html"
  - title: "Add page numbers to PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/use-headers-and-footers/add-numbers.html"
---

# Logical page labels and section restarts

Map thumbnail positions to Roman numerals, Arabic numbers and chapter prefixes.

1. In `All tools > Organize pages > Page labels` specify the front matter by position. Choose **Begin new section**, lowercase Roman style and a starting value of 1 to show i, ii, iii.

2. Repeat on the body range with Arabic style and start at 1. For chapter numbering enter a literal prefix including its separator, such as `A-`. Only the number increments.

![Physical position → 1  2  3  4  5 · New section at 3 → i  ii  1  2  3 · Prefix A- → i  ii  A-1  A-2  A-3](./assets/page-labels.svg)

3. To absorb inserted pages, choose **Extend numbering used in preceding section to selected pages**. This continues both style and sequence from the prior range.

4. Labels affect navigation and thumbnails. To print a folio choose `Edit > Header and footer > Add > Insert Page Number` and set its starting value separately.
