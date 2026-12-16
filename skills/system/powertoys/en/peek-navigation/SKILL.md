---
name: powertoys-peek-navigation
title: "Navigate and pin a Peek preview"
description: "Limit navigation to a selection and keep preview geometry stable across files."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Peek", "Space", "Preview window"]
sources:
  - title: "Peek · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/peek"
---

# Navigate and pin a Peek preview

Limit navigation to a selection and keep preview geometry stable across files.

1. Enable **PowerToys Settings > Peek**. Select one file in Explorer and press **Space**. Select several first to limit browsing to that set.

2. Use the arrows to move among files. In PDF, Markdown or text previews the arrows may scroll content. **Alt+Left/Right** always changes files.

3. Resize and move the preview, then select the pin button. Unpin to resume automatic image-based sizing.

![Select — One or many → Preview — Space → Navigate — Alt + ← / →](./assets/diagram.svg)

4. **Peek window is always on top** controls stacking separately. Disable automatic closing on focus loss to keep the preview alongside another app.

5. Press **Enter** to open with the default app or **Esc** to close. **Delete** sends the current file to the Recycle Bin and advances to the next file.
