---
name: tableau-export-views
title: "Image, PDF and PowerPoint export controls"
description: "Select visual elements, page scaling and slide dimensions for static view exports."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Export Image", "Page Setup", "Print to PDF", "PowerPoint"]
sources:
  - title: "Tableau · Export Views"
    url: "https://help.tableau.com/current/pro/desktop/en-us/save_export_image.htm"
  - title: "Tableau · Print Tableau Views"
    url: "https://help.tableau.com/current/pro/desktop/en-us/printing.htm"
  - title: "Tableau · Create Dashboard Layouts for Different Devices"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dashboards_dsd_create.htm"
---

# Image, PDF and PowerPoint export controls

Image export captures one view. Print settings govern paginated output, while a slide deck follows the selected sheets.

1. Choose **Worksheet → Export → Image**. Select included elements and legend layout. Save as PNG for pixels or SVG for vectors with possible font substitution.

2. Use **File → Page Setup** to adjust orientation, margins, legend placement and print scaling. Set the page count across and down for a wide crosstab.

![Image · PDF · PowerPoint](./assets/controls.svg)

3. On macOS use **File → Print → PDF → Save as PDF**. On Windows use **File → Print to PDF**, then select sheet scope and paper size.

4. For slides choose dashboard **Size → Fixed Size → PowerPoint (1600 × 900)**. Use **File → Export as PowerPoint**. Each selected sheet or story point becomes a static PNG slide reflecting current filters.
