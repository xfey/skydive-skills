---
name: indesign-table-pagination
title: "Repeating table headers, footers and row keeps"
description: "Repeat header and footer rows through threaded frames and control where intact body rows start."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Header Rows", "Footer Rows", "Keep with Next Row", "Start Row"]
sources:
  - title: "Break tables across frames"
    url: "https://helpx.adobe.com/indesign/desktop/add-tables-and-data/format-tables/break-tables-across-frames.html"
  - title: "Add content, headers, and captions to tables"
    url: "https://helpx.adobe.com/indesign/desktop/add-tables-and-data/create-tables/add-content-to-a-table.html"
  - title: "Define and apply table and cell styles"
    url: "https://helpx.adobe.com/indesign/desktop/add-tables-and-data/table-and-cell-styles/table-and-cell-styles.html"
  - title: "Adjust rows, columns, and cells in tables"
    url: "https://helpx.adobe.com/indesign/desktop/add-tables-and-data/format-tables/resize-columns-rows-and-tables.html"
---

# Repeating table headers, footers and row keeps

InDesign keeps each row together automatically. A table continues between rows when its text frame is threaded.

1. **Regions.** Select the top rows with Type and choose `Table > Convert Rows > To Header`. Convert bottom rows to footer rows. Edit the original rows to update repeated copies.

2. **Repeat.** In `Table > Table Options > Headers and Footers` choose every text column, once per frame or once per page. Skip First suppresses the first header. Skip Last suppresses the final footer.

![First frame · Header + body rows 1–2 · Next frame · Header repeats above rows 3–4](./assets/table-pagination.svg)

3. **Pair rows.** Open `Table > Cell Options > Rows and Columns`. Enable Keep with Next Row on the first row of a pair. Start Row can move a row to the next frame or column.

4. **Overflow.** Thread the frame’s out port to the next frame. A row taller than the available depth minus repeated rows cannot split. Reduce its content or give the table more vertical space. Exactly can overset cell text, while At Least allows growth.
