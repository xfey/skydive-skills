---
name: figma-color-profiles
title: "Color profile assignment, conversion and export overrides"
description: "Control sRGB and Display P3 output separately from file-wide changes to color values or appearance."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [color management, Display P3, sRGB, export settings]
sources:
  - title: "Manage color profiles in design files"
    url: "https://help.figma.com/hc/en-us/articles/360039825114-Manage-color-profiles-in-design-files"
  - title: "Export formats and settings for static designs"
    url: "https://help.figma.com/hc/en-us/articles/13402894554519-Export-formats-and-settings-for-static-designs"
  - title: "Export static designs from Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040028114-Export-static-designs-from-Figma"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Color profile assignment, conversion and export overrides

Use an export override when only the deliverable needs sRGB. File-level changes affect everyone editing the design.

- The file name menu shows **File color profile**. **Export → +** adds a separate output configuration for the selected layers.

- **Export settings → Color profile → Same as file** uses the document profile. Choose **sRGB** or **Display P3** to override only this export. Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Export** to review the configured outputs.

- For two profiles, create separate export rows with different **Suffix** values. Use **File → Export** or **Cmd+Shift+E** (Windows **Ctrl+Shift+E**) for batch output.

![Two export profiles preserve the document’s original Display P3 setting](./assets/color-profiles.svg)

- For a document-wide change open **File color profile → Change to sRGB**. Choose **Keep color values (Assign)** when specified hex values must remain exact. Appearance can shift.

- Choose **Keep appearance (Convert)** to preserve appearance as closely as the smaller gamut allows. Color styles and variables keep their values. Review linked swatches separately before adopting the conversion.
