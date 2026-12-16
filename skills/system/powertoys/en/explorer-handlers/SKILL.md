---
name: powertoys-explorer-handlers
title: "Choose File Explorer preview and thumbnail handlers"
description: "Enable only the file types needed in each Explorer surface and diagnose blank previews."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["File Explorer add-ons", "Preview pane", "Thumbnails"]
sources:
  - title: "File Explorer add-ons · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/file-explorer"
---

# Choose File Explorer preview and thumbnail handlers

Enable only the file types needed in each Explorer surface and diagnose blank previews.

1. Open **PowerToys Settings > File Explorer add-ons > Preview Pane**. Enable SVG, Markdown, PDF, source code, QOI or G-code individually. Each enabled handler overrides the existing one for its type.

2. In Explorer press **Alt+P** to toggle the pane and select a file. If blank, check **Folder Options > View > Show preview handlers in preview pane**.

3. Expand SVG to change its checkered shade. Markdown’s **Show local images** permits images within the document’s folder tree while web images remain blocked.

![Pane only — Markdown · Code → Both — SVG · PDF · QOI → Thumbnail only — STL](./assets/diagram.svg)

4. Under **Thumbnail previews** enable SVG, PDF, STL, G-code, binary G-code or QOI separately. Choose large icons to inspect thumbnails.

5. STL has its own background color. Newly enabled thumbnail handlers may need a restart and cloud-managed locations may omit thumbnails.
