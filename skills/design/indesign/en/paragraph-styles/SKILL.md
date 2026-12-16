---
name: indesign-paragraph-styles
title: "Paragraph style inheritance, Next Style and overrides"
description: "Build related style definitions and apply a whole sequence to existing paragraphs."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Paragraph Styles", "Based On", "Next Style", "Clear Overrides"]
sources:
  - title: "Create and edit text styles"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/create-and-edit-text-styles.html"
  - title: "Override text styles"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/override-text-styles.html"
  - title: "Apply sequential text styles to multiple paragraphs"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/apply-sequential-text-styles.html"
  - title: "Keyboard shortcuts"
    url: "https://helpx.adobe.com/indesign/using/default-keyboard-shortcuts.html"
---

# Paragraph style inheritance, Next Style and overrides

**Based On** determines where formatting comes from. **Next Style** determines what follows a paragraph return.

1. **Base.** Open `Window > Styles > Paragraph Styles`. In **New Paragraph Style > General**, choose a base. Change only the attributes that should differ. A new base size propagates unless the derived style sets its own size.

2. **Sequence.** Set A’s Next Style to B, B’s to C and C’s to [Same Style]. Pressing Return (Enter) after A starts B. A forced line break stays in A.

![Based On · B and C inherit from A · Next Style · A → B → C → C](./assets/paragraph-styles.svg)

3. **Apply then Next Style.** Select several paragraphs, right-click A in the panel and choose **Apply “A” then Next Style**. The first paragraph takes A, the second B and all remaining paragraphs C.

4. **Clear Overrides.** A plus indicates local differences. Turn on Style Override Highlighter to locate them. `⌥`‑click (`Alt`‑click) a paragraph style to clear overrides while retaining character styles. Add Shift to remove those too. **Redefine Style** instead changes every use of the definition.
