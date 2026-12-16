---
name: indesign-baseline-grid
title: "Baseline alignment and document grid spacing"
description: "Match a baseline increment to leading, align selected lines and calculate object snapping intervals."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Baseline Grid", "Document Grid", "Leading", "Align to Grid"]
sources:
  - title: "Use a baseline grid"
    url: "https://helpx.adobe.com/indesign/desktop/layout-and-grid-tools/grids/use-a-baseline-grid.html"
  - title: "Use a document grid"
    url: "https://helpx.adobe.com/indesign/desktop/layout-and-grid-tools/grids/use-a-document-grid.html"
  - title: "Set frame grid properties"
    url: "https://helpx.adobe.com/indesign/desktop/layout-and-grid-tools/grids/set-frame-grid-properties.html"
---

# Baseline alignment and document grid spacing

The baseline grid sets a rhythm for type across columns. The document grid supplies horizontal and vertical snap points for objects.

1. **Origin.** In `InDesign > Preferences > Grids` (Windows `Edit > Preferences > Grids`) set **Relative To** to Top Margin, Start to 0 and Increment Every to the body leading, for example 12 pt.

2. **Lines.** In `Paragraph Style Options > Indents and Spacing > Align to Grid`, All Lines snaps each baseline. With 14 pt leading on a 12 pt grid the next usable baseline can be 24 pt away. First Line Only permits 14 pt steps afterward.

![All Lines · 12 pt grid · 14 pt leading → 24 pt · First Line Only · Following lines keep 14 pt leading](./assets/baseline-grid.svg)

3. **Local grid.** Choose `Object > Text Frame Options > Baseline Options > Use Custom Baseline Grid` for a different increment in one frame. The view threshold hides lines when zoomed out without disabling alignment.

4. **Objects.** Set Document Grid to 20 mm with 4 subdivisions for 5 mm steps. Use `View > Grids & Guides` to show the desired grid and enable **Snap to Document Grid** independently.
