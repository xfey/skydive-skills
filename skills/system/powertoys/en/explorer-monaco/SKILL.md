---
name: powertoys-explorer-monaco
title: "Configure Monaco source previews in Explorer"
description: "Format compact JSON and XML for reading and keep scope visible in long files."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["File Explorer add-ons", "Monaco", "JSON", "XML"]
sources:
  - title: "File Explorer add-ons · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/file-explorer"
---

# Configure Monaco source previews in Explorer

Format compact JSON and XML for reading and keep scope visible in long files.

1. Open **PowerToys Settings > File Explorer add-ons > Preview Pane**. Enable and expand **Source code files (Monaco)**.

2. Press **Alt+P** in Explorer and select a source file. **Wrap text** fits long lines inside the pane without horizontal scrolling.

3. **Try to format the source for preview** lays out JSON and XML with indentation. The file on disk stays unchanged.

![Source — JSON · XML → Preview — Wrap + indent → Navigation — Sticky scroll](./assets/diagram.svg)

4. Set **Maximum file size to preview** in KB. If a small file works and a larger one of the same type does not, compare sizes with this threshold.

5. Use **Enable sticky scroll** to keep the enclosing function or class visible. **Show minimap** consumes pane width, so balance it against the font size in points.
