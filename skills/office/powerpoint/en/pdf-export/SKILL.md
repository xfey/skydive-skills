---
name: powerpoint-pdf-export
title: "PDF page ranges, notes and accessibility tags"
description: "Choose static page content and preserve document structure when publishing a PDF."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [PDF, Export, Options, Notes Pages, accessibility tags]
sources:
  - title: "Create accessible PDFs | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/office-accessibility/create-accessible-pdfs"
  - title: "Save PowerPoint presentations as PDF files | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/training/save-powerpoint-presentations-as-pdf-files"
  - title: "Print slides with or without speaker notes | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/print-slides-with-or-without-speaker-notes"
---

# PDF page ranges, notes and accessibility tags

On Mac select `File > Export > PDF`. For a slide subset or notes layout use `File > Print > Show Details`, set the range and layout, then choose `PDF > Save as PDF`.

1. On Windows choose `File > Export > Create PDF/XPS > Options`. Select **All**, **Current slide**, **Selection** or a slide range. Choose **Slides**, **Handouts** or **Notes pages** under **Publish what**.

2. On Windows use **Include hidden slides** only for pages that should appear in the output. **Standard** favors print quality. **Minimum size** reduces image detail for smaller files.

![Slides (1 × 1) · Notes Pages (Slide + notes) · Handouts (2 × 3)](./assets/pdf-export.svg)

3. For tagged output, use Mac **Best for electronic distribution and accessibility** where offered, or Windows **Document structure tags for accessibility**. On Mac the electronic distribution option uses Microsoft’s online service to preserve object hyperlinks. Printing to PDF can lose tags and links.

4. Animations collapse into a static page. Objects that replace one another during playback may overlap. Use separate slide copies for distinct PDF states.
