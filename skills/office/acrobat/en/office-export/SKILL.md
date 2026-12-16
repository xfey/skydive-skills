---
name: acrobat-office-export
title: "Word layout, Excel worksheets and PowerPoint export"
description: "Control paragraph reconstruction, worksheet boundaries, numeric separators and slide conversion."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Export a PDF", "DOCX", "XLSX", "PPTX"]
sources:
  - title: "Convert PDFs to Word formats"
    url: "https://helpx.adobe.com/acrobat/desktop/save-export-documents/convert-to-other-formats/pdf-to-word.html"
  - title: "Convert PDFs to Microsoft Excel formats"
    url: "https://helpx.adobe.com/acrobat/desktop/save-export-documents/convert-to-other-formats/pdf-to-excel.html"
  - title: "Convert PDFs to PowerPoint format"
    url: "https://helpx.adobe.com/acrobat/desktop/save-export-documents/convert-to-other-formats/pdf-to-ppt.html"
---

# Word layout, Excel worksheets and PowerPoint export

Control paragraph reconstruction, worksheet boundaries, numeric separators and slide conversion.

1. Choose `Convert > Microsoft Word > DOCX` or use `All tools > Export a PDF`. Open the settings gear when available. **Retain Flowing Text** prioritizes paragraphs that rewrap. **Retain Page Layout** can create many positioned boxes.

2. Use **Convert to DOCX** for current Word or DOC for older readers. For scanned pages enable recognition and set the content language. A scanned table exported without OCR can remain a picture.

![Word DOCX → Flow / layout · Excel XLSX → Table / page / file · PowerPoint PPTX → Page → slide](./assets/office-export.svg)

3. In `Convert > Microsoft Excel > XLSX > Settings` set **Excel Workbook Settings** to one sheet per table, page or entire document. Match decimal and thousands separators in **Numeric Settings** before **Convert to XLSX**.

4. Choose `Convert > Microsoft PowerPoint PPTX > Convert to PPTX` to rebuild pages as slides. A PDF preserves the visible page, so slide masters, animation timing and spreadsheet formulas cannot be inferred reliably.
