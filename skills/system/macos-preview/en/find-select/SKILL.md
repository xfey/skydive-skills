---
name: macos-preview-find-select
title: "Phrase search and column selection"
description: "Rank PDF matches by frequency and copy one column without adjacent text."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Any Match", "Search Rank", "Text Selection"]
sources:
  - title: "Find text in PDFs · Apple Support"
    url: "https://support.apple.com/guide/preview/find-text-in-pdfs-prvw2014/mac"
  - title: "Select and copy text in a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/select-and-copy-text-in-a-pdf-prvw1020/mac"
  - title: "If you can’t select or copy text in a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/if-you-cant-select-or-copy-text-in-a-pdf-prvw1499/mac"
---

# Phrase search and column selection

Rank PDF matches by frequency and copy one column without adjacent text.

1. `⌘F` focuses the toolbar search field. Type several words together for an exact phrase. Widen the window if the field is hidden.

2. Open the magnifying glass menu and choose **Any Match** to include pages containing any of the words.

3. Choose **Search Rank** to bring pages with more hits to the top, or **Page Order** to read matches in context. Use Next and Previous to step through hits.

![Phrase · A B  /  Any Match · A or B  /  Column · ⌥ + drag](./assets/diagram.svg)

4. Choose `Tools > Text Selection`. Hold `⌥` as you drag vertically over one column, then press `⌘C` to copy characters.

5. For a graphic including cell borders, drag with `Tools > Rectangular Selection` and copy the region instead.

6. If copying is disabled, check `Tools > Show Inspector > Encryption Inspector` for restrictions. Image-only pages may lack searchable text.
