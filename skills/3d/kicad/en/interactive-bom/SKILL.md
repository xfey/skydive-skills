---
name: kicad-interactive-bom
title: "Interactive HTML BOM and footprint highlighting"
description: "Generate a browser-based assembly map with the optional InteractiveHtmlBom plugin."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Project Manager", "InteractiveHtmlBom", "Plugin and Content Manager", "HTML", "Assembly"]
sources:
  - title: "KiCad 9.0 · Project Manager · Plugin and Content Manager"
    url: "https://docs.kicad.org/9.0/en/kicad/kicad.html#plugin-content-manager"
  - title: "KiCad 9.0 · PCB Editor · Action plugins"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#action_plugins"
  - title: "InteractiveHtmlBom · Interactive HTML BOM plugin for KiCad"
    url: "https://github.com/openscopeproject/InteractiveHtmlBom#readme"
---

# Interactive HTML BOM and footprint highlighting

In the KiCad Project Manager open **Plugin and Content Manager**. Search for **Interactive HTML BOM**, select a compatible version and apply pending changes.

- **Tools → External Plugins** in the PCB Editor lists installed action plugins. Launch InteractiveHtmlBom from there or its toolbar icon. This is a third-party extension.

- **Fields** control displayed columns and grouping. Ensure the board contains the required schematic fields, or select a supported extra data source.

![BOM rows · Highlight pads · Board side](./assets/controls.svg)

- **Generate** a self-contained HTML file. Open it locally and choose front, back or both sides. Select a BOM group to locate all matching footprints.

- **Reverse lookup** by clicking a drawn footprint selects its BOM group. Search references and use assembly checkboxes to track progress.
