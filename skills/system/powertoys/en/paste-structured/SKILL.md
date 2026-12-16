---
name: powertoys-paste-structured
title: "Convert clipboard content to Markdown or JSON"
description: "Preserve rich links as markup or convert structured data using local actions."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Advanced Paste", "Markdown", "JSON"]
sources:
  - title: "Advanced Paste · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/advanced-paste"
---

# Convert clipboard content to Markdown or JSON

Preserve rich links as markup or convert structured data using local actions.

1. Copy a formatted selection and open **Advanced Paste** with **Win+Shift+V** at a text insertion point.

2. Choose **Paste as Markdown** for HTML-backed text. A browser link becomes `[label](URL)` and bold text becomes double-asterisk markup.

3. If the clipboard holds only plain text, the original link destination or emphasis may already be gone. Copy from the rendered source to retain those elements.

![Rich link — HTML anchor → Markdown — Link syntax → Structured data — XML → JSON](./assets/diagram.svg)

4. For structured input such as XML, choose **Paste as JSON**. Element names supply keys. Both conversions run locally without a model provider.

5. Assign separate direct shortcuts in **PowerToys Settings > Advanced Paste > Actions**. Markdown and JSON start without default bindings.
