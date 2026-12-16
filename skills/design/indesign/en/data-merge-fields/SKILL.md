---
name: indesign-data-merge-fields
title: "Data Merge text fields, image paths and preview"
description: "Connect delimited records to text and image placeholders and refresh the source without rebuilding the layout."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Data Merge", "CSV", "TSV", "Image Fields", "Preview"]
sources:
  - title: "Data source files overview"
    url: "https://helpx.adobe.com/indesign/desktop/automation-and-scripting/merge-data/data-source-files-overview.html"
  - title: "Add and edit data fields"
    url: "https://helpx.adobe.com/indesign/desktop/automation-and-scripting/merge-data/add-and-edit-data-fields.html"
  - title: "Update, remove, or replace data source files"
    url: "https://helpx.adobe.com/indesign/desktop/automation-and-scripting/merge-data/manage-data-source-files.html"
  - title: "Preview records in the target document"
    url: "https://helpx.adobe.com/indesign/desktop/automation-and-scripting/merge-data/preview-records-in-the-target-document.html"
---

# Data Merge text fields, image paths and preview

The first row names fields. Each subsequent row supplies a record. A leading `@` in a heading designates an image path.

1. **Prepare.** Save comma-delimited CSV or tab-delimited text (TSV as .txt). For multilingual CSV use UTF-8. Quote fields containing commas or embedded line breaks. For versions that split multiline values, use a field per line. For `@image` use an accessible file path per row, copied from Links if needed.

2. **Connect.** In `Window > Utilities > Data Merge` choose **Select Data Source**. Check that the image heading has an image icon. If a spreadsheet interprets @ as a formula, format that heading as text before export.

![Source columns · Text and @image paths · Bound fields · Text cursor and graphic frame](./assets/data-merge-fields.svg)

3. **Bind.** Click a field at the text insertion point or drag an image field onto a graphic frame. Typed angle brackets create ordinary text. Apply styles to the actual placeholder and choose image fitting under Content Placement Options.

4. **Inspect.** Enable Preview and step through records. Remove Blank Lines For Empty Fields works only on otherwise empty lines, including no spaces. Use Update Data Source after saving changed records externally.
