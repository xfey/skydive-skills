---
name: macos-shortcuts-pdf-pages
title: "Make PDF, split pages and reassemble selections"
description: "Control page order by manipulating a list of single-page PDFs."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Split PDF into Pages", "Get Item from List", "Make PDF"]
sources:
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Use list actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-list-actions-apd4dcacc115/7.0/mac/26"
  - title: "Share actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/share-actions-apdaf74d75a5/7.0/mac/26"
---

# Make PDF, split pages and reassemble selections

Control page order by manipulating a list of single-page PDFs.

1. Search for **Make PDF** and supply images, rich text or PDFs in reading order. Expand the card to adjust margins where available.

2. For an existing document add **Split PDF into Pages**. The result is a list of one-page PDFs that can be selected individually.

3. Use **Get Item from List** with an inclusive range to retain contiguous pages. Position 1 is the first physical page, regardless of printed numbering.

![Split PDF into Pages — 1   2   3   4 → Get Item from List — 2 … 3 → Make PDF — 2 pages](./assets/diagram.svg)

4. For a custom order, retrieve each index from the original split result and put those tokens on separate **List** rows in the desired sequence.

5. Pass the reordered list to one **Make PDF** outside the loop. Send the resulting document to **Save File** or **Quick Look**.
