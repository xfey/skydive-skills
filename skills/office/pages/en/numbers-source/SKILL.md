---
name: pages-numbers-source
title: "Numbers source tables and merge column mapping"
description: "Expose custom column headers as fields, remap them and refresh a changed spreadsheet."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Mail Merge", "Numbers", "Add from Spreadsheet", "Add as Fields"]
sources:
  - title: "Add, change, or delete a source file in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/add-change-delete-a-source-file-pages-mac-tanff6015832/14.2/mac/1.0"
  - title: "Add, change, or delete a merge field in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/add-change-or-delete-a-merge-field-tan1ef722d07/15.4/mac/1.0"
  - title: "Populate and create customized documents in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/populate-and-create-customized-documents-tane1871866b/16.0/mac/1.0"
---

# Numbers source tables and merge column mapping

Expose custom column headers as fields, remap them and refresh a changed spreadsheet.

1. In Numbers, give each column a distinct header and keep one record per body row. A workbook can contain multiple tables, so the intended records should occupy a single table.

2. Open `Document > Mail Merge > Add Merge Field > Add from Spreadsheet`. Open the Numbers file, choose the source under **Table** and click **Add as Fields**.

3. **Add Merge Field** now lists the selected table’s column headers. Place the cursor and pick the needed header, or ⌃-click an existing field and use **Change** to remap it.

![Numbers — One record per row · Table — Column headers · Merge fields — Map by header](./assets/diagram.svg)

4. Use `Add Merge Field > [spreadsheet name] > Change` to pick another file or table. Reselect the source after editing values or adding columns in Numbers to refresh Pages.

5. Choose **Remove** under the spreadsheet name to restore Contacts choices. Before merging, use **Populate With** to identify the actual source assigned to each field.
