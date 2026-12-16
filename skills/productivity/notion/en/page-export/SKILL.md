---
name: notion-page-export
title: "Markdown and CSV, HTML and scaled PDF exports"
description: "Choose structured files for reuse, HTML for browsing or a paginated PDF for fixed output."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Markdown & CSV", "HTML", "PDF"]
sources:
  - title: "Export your content"
    url: "https://www.notion.com/help/export-your-content"
  - title: "Relations & rollups"
    url: "https://www.notion.com/help/relations-and-rollups"
---

# Markdown and CSV, HTML and scaled PDF exports

Choose structured files for reuse, HTML for browsing or a paginated PDF for fixed output.

1. Open `•••` and choose `Export`, under `More` if collapsed. Under `Export format` choose `Markdown & CSV`. Regular pages become Markdown, full-page databases become CSV and callouts use embedded HTML.

2. Enable `Include subpages` for separate page files in the ZIP. Relation columns export as plain URL text, so the file alone cannot reconstruct the links.

3. Select `HTML` to browse pages with local assets. Include subpages for separate HTML files. Disable `Create folders for subpages` to shorten Windows extraction paths.

![Markdown & CSV — Pages + rows · HTML — Nested files · PDF — Paper size + scale](./assets/diagram.svg)

4. For `PDF` choose `Page format` for paper size. Lower `Scale percent` to fit wider tables or increase it for larger type. Use `Include content` to control media.

5. Business and Enterprise can include subpages as separate PDFs in one ZIP. An export captures the selected content at export time.
