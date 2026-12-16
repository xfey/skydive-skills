---
name: zotero-citation-locators
title: "Page locators, prefixes, suffixes and Omit Author"
description: "Customize one occurrence of a source without changing the item’s publication pages or other citations."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Locator", "Prefix", "Suffix", "Omit Author"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · Using the Zotero Word Plugin"
    url: "https://www.zotero.org/support/word_processor_plugin_usage"
  - title: "Zotero · Using Zotero with Google Docs"
    url: "https://www.zotero.org/support/google_docs"
  - title: "Zotero 8 · en-US · integration.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/integration.ftl"
---

# Page locators, prefixes, suffixes and Omit Author

Inside a citation use **Zotero > Add/Edit Citation**, then click the source bubble. These controls belong to that occurrence of that work.

1. Use the default page locator for `127-129` or choose a different unit such as chapter or volume. Let the style supply page abbreviations. Leave the article’s full page range in the library.

2. In Quick Format, type `p34` after selecting the item and before inserting the citation to supply page 34. In Zotero 8’s English dialog type `line 10` after a source and press `Return` (`Enter`) to set a line locator.

![Item pages → 120–149 · Cited passage → 127–129 · Author in prose → (2024, pp. 127–129)](./assets/citation-locators.svg)

3. Use **Prefix** for lead-in words such as “see” and **Suffix** for a detail without a locator type. Keep explanatory text inside these fields so it survives a refresh.

4. When the author is already in the sentence, check **Omit Author** (sometimes called suppress author) for an author-date citation. The bibliography still includes the author.
