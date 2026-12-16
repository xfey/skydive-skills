---
name: acrobat-form-data
title: "Reset, export and import form values"
description: "Exchange data without the page artwork and configure a selective reset button."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Reset a form", "Import data", "FDF", "XFDF", "XML"]
sources:
  - title: "Collect and manage PDF form data"
    url: "https://helpx.adobe.com/acrobat/using/collecting-pdf-form-data.html"
  - title: "Form fields general settings"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-settings.html"
  - title: "Add and test barcode fields"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/insert-barcodes/add-barcode-fields.html"
---

# Reset, export and import form values

Exchange data without the page artwork and configure a selective reset button.

1. In `All tools > Prepare a form > Options > Export data` choose FDF, XML-based XFDF, XML or TXT. Save the data before clearing the form. Reusing values requires a form with matching field names.

2. Choose **More > Clear form** where available to restore defaults. For a dedicated reset control add a button and open **Properties > Actions**. Set **Select Trigger** to **Mouse Up** and **Select Action** to **Reset a form**.

![Export → Qty → 3 · Reset → Qty → 1 · Import → Qty → 3](./assets/form-data.svg)

3. Click **Add** and select the fields to reset. Leave persistent identifiers out. Defaults can include checked boxes or initial text, so a reset can leave visible values.

4. Return to **Options > Import data**, select the matching format and open the data file. Imported values overwrite corresponding fields. Blank incoming fields can leave old data intact. Clear old entries first when the record has blank or missing fields.
