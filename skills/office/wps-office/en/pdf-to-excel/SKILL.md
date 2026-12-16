---
name: wps-office-pdf-to-excel
title: "PDF tables to Excel worksheets"
description: "Choose OCR, table fidelity and worksheet boundaries before generating XLSX."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS PDF", "To Excel", "PDF pages", "One sheet", "Separate"]
sources:
  - title: "Guide to Using PDF to Excel Feature in WPS PDF for Mac"
    url: "https://help.wps.com/c/wps-pdf-editing-collaboration/2082360719985422338-guide-to-using-pdf-to-excel-feature-in-wps-pdf-for-mac"
  - title: "Guide to Using PDF to Excel Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-conversion/2080534253908807682-guide-to-using-pdf-to-excel-feature-in-wps-pdf"
---

# PDF tables to Excel worksheets

Choose `Convert > To Excel` in WPS PDF. Set the relevant pages in the converter. The desktop converter may require a subscription.

1. On Mac run OCR on scanned pages first and use **Precise** if columns shift. Windows offers **Standard Conversion** and **Scanned File Conversion** in the mode list.

2. Use **Merge Method** on Mac (**Merge Settings** on Windows). Combine successive pages of the same table in one sheet when their columns align.

![PDF pages · One sheet · Separate](./assets/pdf-to-excel.svg)

3. Select separate sheets for unrelated layouts. Windows can convert each page to a worksheet. Mac versions can also offer separation by detected table.

4. Choose an output folder and start conversion. In the XLSX inspect repeated headers, merged cells and whether numeric values came across as text.
