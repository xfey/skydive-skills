---
name: indesign-footnotes-endnotes
title: "Footnote layout, endnote scope and conversion"
description: "Control where notes collect, how they restart and whether footnotes span columns."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Footnotes", "Endnotes", "Span Footnotes Across Columns", "Convert"]
sources:
  - title: "Create and manage footnotes"
    url: "https://helpx.adobe.com/indesign/desktop/indexes-and-references/footnotes-and-endnotes/create-and-manage-footnotes.html"
  - title: "Change footnote numbering and layout options"
    url: "https://helpx.adobe.com/indesign/desktop/indexes-and-references/footnotes-and-endnotes/change-footnote-numbering-and-layout-options.html"
  - title: "Span footnotes across columns"
    url: "https://helpx.adobe.com/indesign/desktop/indexes-and-references/footnotes-and-endnotes/span-footnotes.html"
  - title: "Change endnote numbering and layout"
    url: "https://helpx.adobe.com/indesign/desktop/indexes-and-references/footnotes-and-endnotes/change-endnote-numbering-and-layout.html"
  - title: "Convert footnotes and endnotes"
    url: "https://helpx.adobe.com/indesign/desktop/indexes-and-references/footnotes-and-endnotes/convert-footnotes-endnotes.html"
---

# Footnote layout, endnote scope and conversion

A reference marker ties a note to text. Footnotes follow the reference column or page, while endnotes collect in a separate frame.

1. **Insert.** Use `Type > Insert Footnote` or `Type > Insert Endnote` at the caret. Style the generated reference with a character style and the note body with a paragraph style.

2. **Footnotes.** Open `Type > Document Footnote Options`. Set numbering restart and separator. Book files do not continue footnote counters automatically, so specify Start At for each document. In Layout set minimum space, rule and Allow Split Footnotes. Span Footnotes Across Columns uses the full frame width.

![Footnotes · Notes at the foot of each column · Endnotes · References lead to a separate frame](./assets/footnotes-endnotes.svg)

3. **Frame exception.** In `Object > Text Frame Options > Footnotes` enable overrides to set spanning locally. For endnotes use `Type > Document Endnote Options`. Choose Story or Document scope and continuous or per-story numbering.

4. **Convert.** Choose `Type > Convert Footnotes and Endnotes`, direction and Selection or Document scope. Conversion moves note content and preserves the association with its reference.
