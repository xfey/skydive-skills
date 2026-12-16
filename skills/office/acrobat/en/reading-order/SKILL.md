---
name: acrobat-reading-order
title: "Reading Order regions and artifacts"
description: "Separate columns, reorder page regions and keep decorative elements out of the reading sequence."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Reading Order", "Order panel", "Artifact"]
sources:
  - title: "Reading Order tool for PDFs (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/touch-reading-order-tool-pdfs.html"
  - title: "Edit document structure with the Content and Tags panels (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/editing-document-structure-content-tags.html"
  - title: "Create and verify PDF accessibility (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/create-verify-pdf-accessibility.html"
---

# Reading Order regions and artifacts

Separate columns, reorder page regions and keep decorative elements out of the reading sequence.

1. Open `All tools > Prepare for accessibility > Fix reading order` in single-page view. Enable **Show Page Content Groups** and **Page Content Order**. Numbers identify regions, including blocks that accidentally combine columns.

2. Drag around the first column and choose **Text/Paragraph**, then tag the second separately. Use Shift-click to add missed content to a selection. Assign **Heading 1** or **Heading 2** to actual headings.

![Region 1 → Heading · Regions 2 → 3 → Left → right · Artifact → Skip decoration](./assets/reading-order.svg)

3. Choose **Show Order Panel** and drag regions at the insertion line. Place the heading before its text and follow one column to the end before the next. Also inspect the resulting order in the tags tree.

4. Select purely decorative rules or repetitive furniture and click **Background/Artifact**. They remain on the printed page and leave the logical flow. Keep meaningful illustrations as **Figure** with alternate text.
