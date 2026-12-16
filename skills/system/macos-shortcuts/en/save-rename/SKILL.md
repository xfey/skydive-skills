---
name: macos-shortcuts-save-rename
title: "Save File destinations, overwrites and Rename File"
description: "Name a generated result or rename an existing file in place."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Save File", "Subpath", "Overwrite If File Exists", "Rename File"]
sources:
  - title: "Share actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/share-actions-apdaf74d75a5/7.0/mac/26"
  - title: "Use list actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-list-actions-apd4dcacc115/7.0/mac/26"
  - title: "Adjust variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/adjust-variables-apda36b9018b/7.0/mac/26"
---

# Save File destinations, overwrites and Rename File

Name a generated result or rename an existing file in place.

1. Search for **Save File** and select the generated content. Expand the card and enable **Ask Where to Save** for a save dialog on each run.

2. Turn it off to choose a destination folder in the editor. Enter a **Subpath** relative to that folder, such as `Exports/report.txt`.

3. Use **Set Name** before saving to supply a filename for an unnamed result. Keep the suffix consistent with the actual encoded format.

![Set Name — report.txt → Save File — Exports/report.txt → Rename File — final.txt](./assets/diagram.svg)

4. Enable **Overwrite If File Exists** only for a destination intended to be replaced. For separate versions include a date or **Repeat Index** in the name.

5. To change an existing item in place add **Rename File** and point it at the saved file. Pass the renamed result to subsequent file actions.
