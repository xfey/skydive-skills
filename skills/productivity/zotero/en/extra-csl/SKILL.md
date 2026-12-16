---
name: zotero-extra-csl
title: "CSL variables and citation keys in Extra"
description: "Supply missing DOI and original dates, handle field precedence and separate citation keys from formatted citations."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Extra", "Original Date", "Citation Key", "CSL"]
sources:
  - title: "Zotero · Zotero Item Types and Fields"
    url: "https://www.zotero.org/support/kb/item_types_and_fields"
  - title: "Zotero · Citation Styles"
    url: "https://www.zotero.org/support/styles"
  - title: "Zotero 8 · en-US · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.properties"
---

# CSL variables and citation keys in Extra

In **Info > Extra**, put one `Variable: value` per line at the top, above free text. Keep English keys and an ASCII colon even in a localized interface.

1. Use `DOI: 10.1000/182` when a type lacks a DOI field. Prefer the dedicated field when present. Most Extra variables cannot override a populated field.

2. `Original Date: 1886-04-01` supplies the original publication date separately from a reprint’s date. Use ISO order. A CSL style must request the original date to display it.

![DOI → 10.1000/182 · Original Date → 1886-04-01 · Citation Key → chen2024](./assets/extra-csl.svg)

3. CSL date and type overrides are special. For example, `Issued: 2020` can change the date used in citations even if **Date** is filled.

4. `Citation Key: chen2024` is a key recognized by compatible exporters and tools such as Better BibTeX. Use the dedicated **Citation Key** field when available. Automatic Better BibTeX key rules require that plugin.
