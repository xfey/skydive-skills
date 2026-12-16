---
name: acrobat-form-barcodes
title: "Barcode fields and encoded form values"
description: "Specify the field set, payload format and error correction for a printed form barcode."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Barcode", "Encode Using", "PDF417", "QR Code", "Data Matrix"]
sources:
  - title: "Add and test barcode fields"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/insert-barcodes/add-barcode-fields.html"
  - title: "Field specific properties"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-properties.html"
  - title: "Barcodes overview"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/insert-barcodes/barcodes.html"
---

# Barcode fields and encoded form values

Specify the field set, payload format and error correction for a printed form barcode.

1. Choose `All tools > Prepare a form > Barcode` and draw the region. Switch to **Select**, double-click the field and open **Value**. Enable **Preferences > Forms > Automatically calculate field values** for updates.

2. Under **Encode Using** select XML for named values or **Tab Delimited** for compact ordered data. Use **Pick** to select input fields. Fields created later must be added to this selection manually.

![Selected fields → ID + Qty · Encode Using → XML / tabs · Symbology → QR / PDF417](./assets/form-barcodes.svg)

3. In **Options > Symbology** choose PDF417, QR Code or Data Matrix and set **Decode Condition** for the capture method. Higher error correction on PDF417 or QR requires more space for the same payload.

4. Use **Preview** with the longest expected entries. A grayed-out code can indicate overflow. Enlarge the field or encode fewer values, then test the printed code with the intended reader. Use **More > Clear Form** before saving the template.
