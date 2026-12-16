---
name: indesign-numbered-lists
title: "Named lists and multilevel numbering"
description: "Continue one counter across stories and restart subordinate levels after a higher-level number changes."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Bullets and Numbering", "Define Lists", "Continue Numbers Across Stories"]
sources:
  - title: "Define and manage list options"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/lists-and-numbering/define-and-manage-list-options.html"
  - title: "Create multi-level lists"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/lists-and-numbering/create-multi-level-lists.html"
  - title: "Restart or continue numbered lists"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/lists-and-numbering/restart-or-continue-numbered-lists.html"
  - title: "Create a running list with paragraph styles"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/lists-and-numbering/create-a-running-list.html"
---

# Named lists and multilevel numbering

A named list connects numbered paragraphs even when other text or separate frames intervene.

1. **Counter.** Open `Type > Bulleted & Numbered Lists > Define Lists`. Create a list and enable **Continue Numbers across Stories**. For book-wide sequencing also allow continuation from the previous document.

2. **Styles.** In `Paragraph Style Options > Bullets and Numbering`, choose Numbers and assign the same list to each level. Bullets use a symbol without advancing a numbered sequence.

![Shared list · Counter continues in another story · Restart after level 1 · Second level returns to 1](./assets/numbered-lists.svg)

3. **Hierarchy.** Set Level 2 and use **Insert Number Placeholder** for Level 1 before the current number. `^1.^#^t` gives the parent number, a period, current number and tab. Restart level 2 after level 1.

4. **Position.** Match a positive left indent with a negative first-line indent and set the tab at the text start. Use **Continue Numbering** to remove a local restart. Thread frames when reading order must determine numbering.
