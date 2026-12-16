---
name: word-page-number-formats
title: "Page number formats, restarts and section totals"
description: "Switch numeral formats between sections and choose a section or document page count for the denominator."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Format Page Numbers", "PAGE", "SECTIONPAGES", "NUMPAGES"]
sources:
  - title: "Start page numbering later in your document | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/start-page-numbering-later-in-your-document"
  - title: "Add different page numbers or number formats to different sections in Word for Mac | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/add-different-page-numbers-or-number-formats-to-different-sections-in-word-for-mac"
  - title: "How can I get a different header/footer on the second page?"
    url: "https://www.addbalance.com/word/headersfooters.htm"
---

# Page number formats, restarts and section totals

The **PAGE** field reads the current section’s numbering settings. Linking a footer shares its content while numbering can still restart.

1. Before the numbering change insert `Layout > Breaks > Next Page` under Section Breaks. Open the footer and use `Insert > Page Number` to place a live number.

2. Choose **Page Number > Format Page Numbers** (Mac **Page Number > Format** in the dialog). Select `i, ii, iii` for preliminary pages and `1, 2, 3` in the following section.

![Section 2 starts at 1 after two preliminary pages](./assets/page-number-formats.svg)

3. Choose **Start at** 1 or **Continue from previous section**. **Different First Page** hides a number if its footer is empty, but that page still counts.

4. For a local total insert `{ PAGE } / { SECTIONPAGES }`. Use `NUMPAGES` for the whole file. Create each brace pair with `⌘F9` (`Ctrl+F9`), then press `F9`.
