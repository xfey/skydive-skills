---
name: word-paragraph-pagination
title: "Paragraph pagination and widow control"
description: "Distinguish line, paragraph and adjacent-paragraph constraints when text flows across pages."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Keep with next", "Keep lines together", "Widow/Orphan control", "Page break before"]
sources:
  - title: "Use Line and Page Breaks settings in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/line-and-page-breaks"
  - title: "Keyboard shortcuts in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/word/keyboard-shortcuts-in-word"
  - title: "Adjust indents and spacing | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/adjust-indents-and-spacing"
---

# Paragraph pagination and widow control

Word places text according to all active pagination rules. A chain of linked paragraphs can leave a large gap at a page boundary.

1. Choose `Format > Paragraph > Line and Page Breaks` (Windows `Home > Paragraph` dialog launcher). Open the same panel through **Modify Style > Format** to control a whole class of paragraphs.

2. **Widow/Orphan control** prevents a single first or last line being stranded across a page break. **Keep lines together** moves the whole paragraph if it can fit on a page.

![Where the page can break](./assets/paragraph-pagination.svg)

3. Set **Keep with next** on a heading or a caption above a table. Leave it off the last paragraph in a group so the chain can end there.

4. Use **Page break before** on the top heading style for a repeatable new-page start. Remove redundant manual breaks with ¶ visible to avoid an extra page.
