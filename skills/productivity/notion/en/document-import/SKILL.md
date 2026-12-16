---
name: notion-document-import
title: "Markdown, HTML and folder imports"
description: "Document import converts markup to editable blocks. A ZIP can preserve a directory hierarchy and local assets."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Text & Markdown", "HTML", "ZIP"]
sources:
  - title: "Import data into Notion"
    url: "https://www.notion.com/help/import-data-into-notion"
---

# Markdown, HTML and folder imports

Document import converts markup to editable blocks. A ZIP can preserve a directory hierarchy and local assets.

1. In desktop or web use `Settings → Import → Text & Markdown`. Select one or more `.md` or `.txt` files.

2. Standard headings, lists and code blocks convert to native blocks. Recreate anchor links and tool-specific extensions separately.

3. For web documents choose `Settings → Import → HTML`. Keep referenced assets with the HTML. Heading levels deeper than H3 collapse to H3.

![Text & Markdown — Headings + lists · HTML — H4 becomes H3 · ZIP — Nested pages](./assets/diagram.svg)

4. Zip the containing folder with its relative paths intact. Select the ZIP importer to retain nested folders and include local images.

5. Inside an archive, HTML and Markdown become pages while CSV files create databases. For complex tables, separate the structured data into CSV.
