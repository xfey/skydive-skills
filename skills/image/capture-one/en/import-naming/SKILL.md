---
name: capture-one-import-naming
title: "Import naming tokens and counter sources"
description: "The tokens available in Format depend on whether Capture One is importing, tethering or exporting."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Image Name", "Camera Counter", "Job Name", "Sub Name"]
sources:
  - title: "How can I name images on import into a Catalog?"
    url: "https://support.captureone.com/hc/en-us/articles/360002515578-How-can-I-name-images-on-import-into-a-Catalog"
  - title: "Tokens and their definitions"
    url: "https://support.captureone.com/hc/en-us/articles/360002578618-Tokens-and-their-definitions"
  - title: "Cross Recipe Tokens tool"
    url: "https://support.captureone.com/hc/en-us/articles/4406101439633-Cross-Recipe-Tokens-tool"
  - title: "Naming images when capturing"
    url: "https://support.captureone.com/hc/en-us/articles/360002550337-Naming-images-when-capturing"
---

# Import naming tokens and counter sources

The tokens available in **Format** depend on whether Capture One is importing, tethering or exporting.

1. Open **Import Images > Naming > Format > …**. Insert **[Image Name]** for the source stem. Drag tokens to reorder them and type a literal hyphen or underscore between chips.

2. From 16.9 on macOS (16.9.1 on Windows), **[Source Filename]** recalls the original name after renaming. Use **[4 Digit Counter]** for a padded sequence. Set the import counter in Naming’s **…** menu and read **Sample** before importing.

![Image Name (DSC_8042) · 4 Digit Counter (0001 → 0002) · Job Name (Shared across recipes)](./assets/controls.svg)

3. During tethering **[Camera Counter]** uses the number supplied by the camera. The Capture One capture counter advances separately.

4. For export, fill **Cross Recipe Tokens > Job Name** and insert **[Job Name]** in each recipe. **[Sub Name]** was retired in 14.3. Enter recipe-specific text directly in Format.
