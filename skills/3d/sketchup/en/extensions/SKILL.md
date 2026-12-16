---
name: sketchup-extensions
title: "Extension Warehouse and Extension Manager"
description: "Install an RBZ, identify the loaded extension and distinguish disabling from uninstalling."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Extension Warehouse", "Extension Manager", "RBZ", "Update"]
sources:
  - title: "SketchUp · Getting Started in the Extension Warehouse"
    url: "https://help.sketchup.com/en/extension-warehouse/getting-started-extension-warehouse"
  - title: "SketchUp · Adding Extensions to SketchUp"
    url: "https://help.sketchup.com/en/extension-warehouse/adding-extensions-sketchup"
  - title: "SketchUp · Manually Downloading Extensions"
    url: "https://help.sketchup.com/en/extension-warehouse/installing-trial-extension"
  - title: "SketchUp · Managing Extensions"
    url: "https://help.sketchup.com/en/extension-warehouse/managing-extensions"
---

# Extension Warehouse and Extension Manager

**Extensions → Extension Warehouse** opens the catalog inside SketchUp. Sign in, search by name, open the listing and check supported SketchUp versions and platforms.

- Click **Install** on the listing to add the extension directly. An RBZ downloaded in a browser uses the local installation route. Leave the package compressed.

- Open **Extensions → Extension Manager → Install Extension**, choose the `.rbz` file and confirm the publisher prompt for a trusted package. Expand the extension entry to inspect developer and signature details.

![Local package → install · Installed  ·  enabled or disabled](./assets/controls.svg)

- On **Home**, toggle the individual extension and apply changes. Disabling keeps its files installed. Restart when prompted to unload or activate commands.

- Use **Manage → Update** for available updates or **Uninstall** to remove the installed package. A developer-managed license may have separate activation controls.

- For a loaded tool without a visible button, check **View → Tool Palettes** (Windows **View → Toolbars**) and the extension’s documented menu. **Shift+S** searches available commands.
