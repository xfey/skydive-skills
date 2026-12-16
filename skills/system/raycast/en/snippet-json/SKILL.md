---
name: raycast-snippet-json
title: "Move snippet libraries with JSON"
description: "Preserve names, text and triggers in an editable file and handle duplicate keywords."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Import Snippets", "Export Snippets", "JSON", "Keyword"]
sources:
  - title: "Snippets · Raycast Manual"
    url: "https://manual.raycast.com/snippets"
  - title: "Import & Export · Raycast Manual"
    url: "https://manual.raycast.com/import-export"
---

# Move snippet libraries with JSON

Preserve names, text and triggers in an editable file and handle duplicate keywords.

1. Run **Export Snippets** and save the `.json` file. It contains readable text. **Export Settings & Data** creates an encrypted `.rayconfig` instead.

2. Keep a top-level array, even for one snippet. Each object requires `name` and `text`. Add `keyword` only for automatic expansion.

3. A minimal import with a trigger is `[{"name":"Stamp","text":"{date}","keyword":";;dt"}]`.

![name → Required lookup title · text → Required replacement · keyword → Optional trigger](./assets/diagram.svg)

4. Encode a line break as `\n` inside a JSON string. Escape quotation marks in placeholders, as in `"text":"{argument name=\"city\"}"`.

5. Run **Import Snippets**, select the file and review the preview before confirming. For a disabled file picker entry, check the extension and JSON structure.

6. Check the import summary for skipped items and keywords already in use. Find the new entry in **Search Snippets** and assign an unused **Keyword** if needed.
