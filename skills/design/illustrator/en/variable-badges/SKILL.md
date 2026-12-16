---
name: illustrator-variable-badges
title: "Generate event badges from CSV data sets"
description: "Bind text and linked portraits to Variables and export one numbered file for each row with Actions."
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

# Generate event badges from CSV data sets

One badge template can serve every attendee. Keep the name editable and the sample portrait linked.

1. Prepare a UTF-8 CSV with header `Name,@Photo` and one row per person, such as `Lin,/Users/me/lin.jpg` (Windows `Lin,C:\Photos\lin.jpg`). Use absolute paths. Only the header takes **@**.
2. Open `Window > Variables` and click **Import**. Choose the CSV. With **Selection (V)** select the whole name object, select **Name** in the panel and click **Make Object Dynamic**.

![Bind two columns to the badge · Name and linked image fields · Text and portrait placeholders](./assets/setup.svg)

3. Select the linked portrait and bind it to **Photo** the same way. Step through **Data Set** entries to check the longest name and portrait framing.
4. In `Window > Actions` create a new action and click **Record**. Use `File > Export > Export As` to export a PNG with **Use Artboards** enabled. Stop recording.
5. From the **Actions** menu choose **Batch**. Select that action, set **Source > Data Sets**, enable **Override Action “Export” Commands**, choose the folder and select **File + Number** for unique outputs.

![Batch by data set · Preview a different attendee · One numbered PNG per row](./assets/result.svg)
