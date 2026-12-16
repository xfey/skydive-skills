---
name: powerpoint-high-resolution-images
title: "High-resolution PNG export and pixel dimensions"
description: "Calculate slide export dimensions and control pixel output on Mac and Windows."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [PNG, DPI, ExportBitmapResolution, Slide Size]
sources:
  - title: "How to export high-resolution (high-dpi) slides from PowerPoint | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/troubleshoot/microsoft-365-apps/powerpoint/change-export-slide-resolution"
  - title: "Save a slide as an image or as a separate presentation file | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/save-a-slide-as-an-image-or-as-a-separate-presentation-file"
  - title: "Change the size of your PowerPoint slides | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/change-the-size-of-your-powerpoint-slides"
---

# High-resolution PNG export and pixel dimensions

Use width in inches × target DPI for pixel width. For a 13⅓ × 7.5 inch widescreen slide, 96 dpi gives 1280 × 720 and 300 dpi gives 4000 × 2250.

1. On Mac select `File > Export > File Format > PNG`. Choose **Save Current Slide Only** or all slides and enter **Width** and **Height** in pixels at the slide ratio.

2. On Windows choose `File > Save As > PNG Portable Network Graphics Format`, then **Just This One** or **All Slides**. The default bitmap export uses 96 dpi.

![Widescreen (13⅓ × 7.5 in) · 96 dpi (1280 × 720) · 300 dpi (4000 × 2250)](./assets/high-resolution-images.svg)

3. For a Windows per-user default, close PowerPoint. In Registry Editor back up `HKEY_CURRENT_USER\Software\Microsoft\Office\16.0\PowerPoint\Options`. Create or edit the DWORD (32-bit) `ExportBitmapResolution` there, select **Decimal** and enter 300.

4. Reopen and export. Restore the old value or remove a newly created value to revert. Microsoft 365 for Windows limits output to 100 million pixels per slide. Enlarging a low-resolution bitmap cannot add detail.
