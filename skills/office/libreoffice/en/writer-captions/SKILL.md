---
name: libreoffice-writer-captions
title: "Caption sequences and figure references"
description: "Maintain separate counters for figures and tables and reuse their numbers."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Caption", "Category", "Numbering"]
sources:
  - title: "Using Captions"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/captions.html"
  - title: "Inserting Cross-References"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/references.html"
---

# Caption sequences and figure references

Select the object and choose `Insert > Caption`. Writer creates a numbered caption associated with it.

1. Choose a category to select a numbering sequence. A separate category starts an independent sequence.

2. Choose the number format and caption position. The separator sits between the generated label and your description.

![Category · Sequence · Reference](./assets/writer-captions.svg)

3. Use `Insert > Cross-reference` and pick the caption category. Insert just the number, the category with number or the caption text.

4. After reordering, update fields with `F9`. Keep the generated number field intact when rewriting the description.
