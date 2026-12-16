---
name: zotero-csl-installation
title: "Install CSL styles and select GB/T 7714 variants"
description: "Find styles by standard, edition and citation system, then apply an installed style to a document."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Style Manager", "GB/T 7714", "CSL", "Zotero Style Repository"]
sources:
  - title: "Zotero · Citation Styles"
    url: "https://www.zotero.org/support/styles"
  - title: "Zotero · Cite"
    url: "https://www.zotero.org/support/preferences/cite"
  - title: "Zotero Style Repository"
    url: "https://www.zotero.org/styles"
---

# Install CSL styles and select GB/T 7714 variants

Open **Settings > Cite > Style Manager > Get Additional Styles…** (**Get additional styles…** in 7) to search the Zotero Style Repository. Click the desired title and confirm installation.

1. Search for `7714`. Match the required edition first, such as GB/T 7714-2015 or GB/T 7714-2025. Then check the parenthetical variant and language in the title.

2. For numbered references look for `China National Standard GB/T 7714-2015 (numeric, 中文)` or its required edition. Choose `author-date` for names and years, or `note` for note citations.

![Numeric → (1) · Author-date → (Chen, 2024) · Note → Footnote / endnote](./assets/csl-installation.svg)

3. For a local `.csl`, use the manager’s **+** or **Add from File…**. A dependent journal style can rely on a parent style for its formatting rules.

4. In the word processor, choose the new style in **Document Preferences**. For clipboard output set **Export > Quick Copy > Item Format** separately.
