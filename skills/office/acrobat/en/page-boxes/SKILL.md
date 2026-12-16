---
name: acrobat-page-boxes
title: "Crop pages and set production page boxes"
description: "Separate visible bounds from sheet size, finished trim, bleed and meaningful artwork."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Set Page Boxes", "CropBox", "TrimBox", "BleedBox", "ArtBox"]
sources:
  - title: "Crop pages in PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/organize-pages/crop-pages.html"
  - title: "Preview output (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/previewing-output-acrobat-pro.html"
---

# Crop pages and set production page boxes

Separate visible bounds from sheet size, finished trim, bleed and meaningful artwork.

1. Choose `Edit > Crop page`. Drag across the area to keep, adjust the handles and double-click inside to open **Set Page Boxes**. Turn on **Show All Boxes** to compare boundaries.

2. Under **Margin Controls**, select **CropBox** for the visible or printable window. **MediaBox** defines the physical sheet. Use **Change Page Size** to add sheet area without scaling the artwork.

![MediaBox → 216 × 303 mm · BleedBox → 3 mm each side · TrimBox → 210 × 297 mm](./assets/page-boxes.svg)

3. **TrimBox** marks the finished size. **BleedBox** extends outside trim for edge ink, within the sheet. **ArtBox** bounds meaningful artwork. Changing a box cannot generate missing bleed pixels.

4. Specify **Page Range** before confirming. **Remove White Margins** fits content. **Set To Zero** clears margins on the selected box. Cropping hides content that can reappear after a reset.
