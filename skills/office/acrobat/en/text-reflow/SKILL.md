---
name: acrobat-text-reflow
title: "Text block reflow and font fallback"
description: "Rewrap existing text, distinguish embedded fonts from installed faces and set editing defaults."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Edit PDF", "Text boxes", "Fallback font", "Embedding"]
sources:
  - title: "Change, replace, or delete text"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/edit-text-in-pdfs/modify-text.html"
  - title: "Adjust text boxes"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/edit-text-in-pdfs/adjust-text-boxes.html"
  - title: "Set default fonts"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/edit-text-in-pdfs/set-default-font.html"
---

# Text block reflow and font fallback

Rewrap existing text, distinguish embedded fonts from installed faces and set editing defaults.

1. Select `Edit > Text` and click inside an existing outline. Drag over characters to replace them. Clicking outside creates a separate block. In the classic workspace start at `Tools > Edit PDF`.

2. Drag a side handle to rewrap within that box at the same point size. Drag the border to move it. Extra lines can overlap the block below because neighboring boxes and later pages do not move automatically.

![Wide block → ABCDE  FGHIJ · Narrow block → ABCDE / FGHIJ · Same type size → 12 pt → 12 pt](./assets/text-reflow.svg)

3. Use `⌘D` (Windows `Ctrl+D`) > **Fonts** to inspect embedding. To insert characters in the original face, install that font locally. With only an embedded copy, Acrobat limits edits in that face to size or color.

4. In `Acrobat > Preferences` (Windows `Menu > Preferences`) open **Content Editing**. **Fallback font for Editing** covers substitutions. **Default font for Add Text** governs new blocks separately.
