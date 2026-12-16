---
name: illustrator-variable-badges
title: "Variables panel: CSV field binding and data set batch export"
description: "Variables maps CSV columns to dynamic objects, and Actions exports each data set with a distinct filename."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Variables, CSV, data sets, Actions, batch export]
sources:
  - title: "Set up data source files"
    url: "https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/automate-actions/set-up-data-source-files.html"
  - title: "Import data source files"
    url: "https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/automate-actions/import-data-source-files.html"
  - title: "Work with variables"
    url: "https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/automate-actions/work-with-variables.html"
  - title: "Create new actions"
    url: "https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/automate-actions/record-actions.html"
  - title: "Batch options"
    url: "https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/automate-actions/batch-options.html"
---

# Variables panel: CSV field binding and data set batch export

Each field defines a variable and each data row supplies a data set. Bind objects once and switch rows without duplicating artboards.

1. **Define CSV fields.** Use headers without spaces, such as `Text,@Image`. Plain names denote text, `@` linked files, `%` graph data and `#` visibility (true/false). Prefix only the header. Use absolute image paths such as `/Users/me/a.png` or `C:\Images\a.png`.
2. **Import and bind.** Click **Import** in `Window > Variables` and select the CSV. With **V**, select the entire text object, choose its variable and click **Make Object Dynamic**. Repeat for a linked image.

![Variables · CSV field types · Text and linked file columns · Bind each object once](./assets/setup.svg)

3. **Preview rows.** Switch **Data Set** entries to inspect text overflow and image bounds. For a visibility field use **Make Visibility Dynamic** on the target object.
4. **Record the export.** In `Window > Actions` create a new action and click **Record**. Use `File > Export > Export As` to set the format and artboard range. Stop recording after export.
5. **Run all rows.** Choose **Batch** from the Actions menu, select the action and set **Source > Data Sets**. Enable **Override Action “Export” Commands** and choose a folder. **File + Number** appends three digits to the document name. **Data Set Name** requires unique names to avoid collisions.

![Batch · Data Sets · Preview the second row · File + Number](./assets/result.svg)
