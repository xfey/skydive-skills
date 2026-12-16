---
name: wps-office-pdf-erase
title: "Erase brush, rectangular selection and masking limits"
description: "Match the page background and distinguish visible cleanup from verified redaction."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS PDF", "Erase", "Brush", "Rectangle", "Text layer"]
sources:
  - title: "Guide to Using Content Erasure Feature in WPS PDF for Mac"
    url: "https://help.wps.com/c/wps-pdf-editing-collaboration/2082377901129674754-guide-to-using-content-erasure-feature-in-wps-pdf-for-mac"
  - title: "Guide to Using Content Erase Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-editing-collaboration/2080534257184559105-guide-to-using-content-erase-feature-in-wps-pdf"
  - title: "User Guide for Document Redaction"
    url: "https://help.wps.com/c/wps-member-services-features/2100068838160789505-user-guide-for-document-redaction"
---

# Erase brush, rectangular selection and masking limits

Open `Edit > Erase` in WPS PDF. Choose **Brush Selection** for irregular marks or **Rectangular Selection** for a straight-edged region. Editing can require membership.

1. Choose a round or square tip and set line thickness from 1 to 12 pt. Drag across the intended area and release to apply.

2. Use **Auto Color Picker** where available for a uniform background. A sampled solid color can leave a patch on a gradient or textured scan.

![Brush · Rectangle · Text layer](./assets/pdf-erase.svg)

3. Undo an overrun with `⌘Z` (`Ctrl+Z`) and repeat at higher zoom. A comment rectangle can be hidden separately from the page content.

4. Visual cleanup alone cannot establish irreversible redaction. Search the saved copy for the original string and inspect copied text, annotations and attachments. These checks can expose residual data but cannot prove its absence.
