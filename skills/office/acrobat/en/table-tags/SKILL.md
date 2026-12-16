---
name: acrobat-table-tags
title: "Table tags, header scope and spanning cells"
description: "Repair row and cell structure so data values remain associated with their headers."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Table Editor", "Header cell", "Scope", "RowSpan", "ColSpan"]
sources:
  - title: "Reading Order tool for PDFs (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/touch-reading-order-tool-pdfs.html"
  - title: "Edit document structure with the Content and Tags panels (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/editing-document-structure-content-tags.html"
  - title: "Create and verify PDF accessibility (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/create-verify-pdf-accessibility.html"
---

# Table tags, header scope and spanning cells

Repair row and cell structure so data values remain associated with their headers.

1. Open `All tools > Prepare for accessibility > Fix reading order`. Turn on **Show Tables And Figures**. Select the entire grid and choose **Table** if detected as loose paragraphs. Keep nearby captions outside the grid.

2. Use **Table Editor** to inspect recognized cell boundaries. For mistakenly combined cells select each cell region separately with Reading Order and choose **Cell**. A genuine merged heading should stay one cell.

![Table → TR → One logical row · TH → Column header · TD → Data cell](./assets/table-tags.svg)

3. Right-click a header in Table Editor > **Table Cell Properties**. Set header cell type and scope to row or column as appropriate. Set **Row Span** or **Column Span** to the number of grid positions covered.

4. In **Accessibility tags** expand Table > TR and verify TH headers and TD data in reading order. Count spans when comparing rows. For complex headers associate cell IDs explicitly and recheck with a screen reader.
