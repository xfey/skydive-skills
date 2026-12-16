---
name: libreoffice-draw-pdf-forms
title: "Form controls and fillable PDF export"
description: "Configure interactive fields in Draw and retain them on export."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Form Controls", "Design Mode", "PDF Forms"]
sources:
  - title: "Form Controls"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/02/01170000.html"
  - title: "Control Properties"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/02/01170100.html"
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_general.html"
---

# Form controls and fillable PDF export

Open `View > Toolbars > Form Controls` and switch on `Tools > Forms > Design Mode` in Draw.

1. Select a text box, check box or list box from the form controls and drag its bounds. Ordinary drawing text remains static.

2. Right-click and open **Control Properties**. Set a distinct name, default value and tab order. For list controls define their entries.

![Design Mode · Properties · PDF form](./assets/draw-pdf-forms.svg)

3. Turn off design mode to type or select values. Switch it back on to reposition a control or change its properties.

4. Use `File > Export As > Export as PDF` and enable **Create PDF form**. Avoid duplicate field names unless shared values are intentional.
