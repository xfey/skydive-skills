---
name: obsidian-pdf-navigation
title: "PDF spreads, text selection links and region syntax"
description: "Set odd or even page pairing, copy a passage with its source and distinguish page embeds from optional rectangular crops."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["PDF", "Display options", "Copy as quote", "Copy link to selection"]
sources:
  - title: "Obsidian Help · PDFs"
    url: "https://help.obsidian.md/pdf"
  - title: "Obsidian Help · Embed files"
    url: "https://help.obsidian.md/embeds"
  - title: "PDF++ · Embedding rectangular selections"
    url: "https://ryotaushio.github.io/obsidian-pdf-plus/embedding-rectangular-selections.html"
---

# PDF spreads, text selection links and region syntax

Obsidian’s desktop PDF viewer can link to a page, a section or selected text. The destination stays in the original PDF.

1. Open a PDF and use **Sidebar options** for **Thumbnails** or **Table of contents**. Right-click a thumbnail to copy its page link. Prefix the pasted link with `!` to embed that page.

2. Under **Display options** choose **Fit width** or **Fit height**. **Two-page (odd)** pairs 1 with 2. **Two-page (even)** leaves page 1 alone and pairs 2 with 3.

![Page numbers at the start of each spread](./assets/pdf-navigation.svg)

3. Find text with `⌘F` (`Ctrl+F`). Use **Whole words** or **Match diacritics** in search settings. Select text and right-click **Copy as quote** for a quotation with a link, or **Copy link to selection** for the link alone.

4. The built-in page embed is `![[file.pdf#page=2]]`. **PDF++** is an optional community plugin. Its `![[file.pdf#page=2&rect=40,60,260,190]]` uses lower-left and upper-right coordinates in PDF units. Without it, use the page link or a text selection.
