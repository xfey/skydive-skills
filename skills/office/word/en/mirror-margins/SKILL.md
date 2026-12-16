---
name: word-mirror-margins
title: "Mirror margins, binding gutter and usable width"
description: "Calculate facing-page text width and reserve extra space along the binding edge."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Mirror margins", "Gutter", "Inside", "Outside"]
sources:
  - title: "Set mirror margins for facing pages | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/set-mirror-margins-for-facing-pages"
  - title: "Use section breaks to change the layout or formatting in one section of your Word document | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/use-section-breaks-to-change-the-layout-or-formatting-in-one-section-of-your-word-document"
---

# Mirror margins, binding gutter and usable width

**Mirror margins** exchanges the inside and outside edges on alternating pages. **Gutter** adds space to the binding edge.

1. Choose `Layout > Margins > Custom Margins` (Mac also `Format > Document > Margins`). Set **Multiple pages** to **Mirror margins**.

2. Set **Inside** at the spine, **Outside** at the fore edge. In a left-bound document the inside is on the right of even pages and left of odd pages.

![Left binding with a 5 mm gutter](./assets/mirror-margins.svg)

3. Enter only the additional binding allowance in **Gutter**. Mirroring assigns its position automatically. For a 210 mm sheet with 20 mm inside, 15 mm outside and 5 mm gutter, text width is 170 mm.

4. Set **Apply to** for the section or whole document. Check **Print Layout** in a two-page spread to see whether the added strip faces the spine.
