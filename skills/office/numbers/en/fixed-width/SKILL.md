---
name: numbers-fixed-width
title: "Fixed-width boundaries and text export"
description: "Place column breaks by character count and decide how multiple tables become text files."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Fixed Width", "Text Encoding", "CSV", "TSV"]
sources:
  - title: "Import an Excel or text file into Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan9f3c54bdc/mac"
  - title: "Export to other file formats in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/export-to-excel-or-another-file-format-tan3b922d4ad/15.4/mac/1.0"
---

# Fixed-width boundaries and text export

Place column breaks by character count and decide how multiple tables become text files.

1. Drag a fixed-width text file onto the Numbers icon. Before editing, select its table and open `Format > Table > Adjust Import Settings > Fixed Width`.

2. Drag the blue arrows in the column address bar to set character counts. A break after character 3 splits `ABC12345` into `ABC` and `12345`.

3. Click in the bar to add a boundary. Drag an arrow up out of the bar to merge adjacent fields. Set **Text Encoding** before judging non-ASCII characters.

![Input → ABC12345 → 8 characters · Break → ABC · 12345 → 3 + 5 · Export → CSV · TSV → Values](./assets/diagram.svg)

4. Enable **Transpose rows and columns** if each record should become a column, then click **Update Table**. Further boundary changes require reopening the file once edits begin.

5. Choose `File > Export To > CSV` or **TSV** for delimited values. Export each table separately or combine them, set **Include table names** and choose encoding under **Advanced Options**.
