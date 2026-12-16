---
name: acrobat-form-responses
title: "Distribute forms, track replies and merge CSV data"
description: "Follow distributed forms in Tracker and consolidate individual responses into a spreadsheet."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Distribute", "Tracker", "Merge data files into spreadsheet", "CSV"]
sources:
  - title: "Track shared PDF forms"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/share-forms/track-forms.html"
  - title: "Collect and manage PDF form data"
    url: "https://helpx.adobe.com/acrobat/using/collecting-pdf-form-data.html"
---

# Distribute forms, track replies and merge CSV data

Follow distributed forms in Tracker and consolidate individual responses into a spreadsheet.

1. In `All tools > Prepare a form` save the template and choose **Distribute** in the desktop distribution workflow. Choose email or an available internal server and specify recipients and response collection. A view-only share link provides no response file.

2. Choose **Options > Track status of forms sent**. In **Tracker > Forms > Distributed** select the form. **View Responses** opens the collection. **Add Recipients** extends the same distribution.

![Distributed form → One field schema · Responses → A.fdf + B.fdf · Spreadsheet → 2 rows · CSV](./assets/form-responses.svg)

3. Opening a returned form can prompt **Add to an existing responses file** or **Create a new responses file**. For a response portfolio, use its **Export Data** control to export the collected records together.

4. For separate returns choose **Prepare a form > Options > Merge data files into spreadsheet > Add Files**. Add completed forms or data files, choose **Export** and save the CSV. Field names determine columns, so renamed fields can split a column.
