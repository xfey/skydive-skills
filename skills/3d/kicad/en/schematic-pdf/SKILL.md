---
name: kicad-schematic-pdf
title: "Interactive hierarchical PDF plots"
description: "Publish navigable schematic pages with symbol field popups and sheet links."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Plot", "Interactive PDF", "Sheet Links", "Property Popups"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Plotting"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#plotting"
  - title: "KiCad 9.0 · Schematic Editor · Plotting options"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#plotting_options"
  - title: "KiCad 9.0 · Schematic Editor · Interactive PDF features"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#interactive-pdf-features"
---

# Interactive hierarchical PDF plots

In the Schematic Editor choose **File → Plot** and select **PDF**. Choose an output directory and a page size that preserves the drawing frame.

- **Plot all pages** includes child sheets so links have targets. A current-page plot is useful for a single isolated drawing.

- **Property popups** expose fields on symbols. Inspect the exported field content before distributing the file.

![PDF page · Child sheet · Property list](./assets/controls.svg)

- **Hierarchical links** jump from sheet symbols and pins to children and from labels back to the parent. They take precedence over popups on those items.

- **Viewer support** varies. If popups fail, test ordinary sheet links separately in a PDF reader that supports internal navigation.
