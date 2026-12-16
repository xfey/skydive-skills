---
name: gimp-tool-presets
title: "Tool preset storage and recall"
description: "Choose which colors, brushes and dynamics return with a saved tool configuration."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Tool Presets", "Tool values", "Resources", "Recall", "Workspace"]
sources:
  - title: "GIMP 3.0 — Tool Presets Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-preset-dialog.html"
  - title: "GIMP 3.0 — Tool Preset Editor"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-preset-editor-dialog.html"
---

# Tool preset storage and recall

A tool preset can switch tools and restore their options together. Resource checkboxes determine what follows the switch.

`Windows > Dockable Dialogs > Tool Presets`

1. Configure the tool first. Use the new preset button to capture its current settings and give the preset a distinctive name.
2. Open its editor. Enable the stored brush or dynamics when a stroke depends on that resource.
3. Leave foreground and background colors unchecked to reuse the same settings with the current swatches.

![Tool values · Resources · Recall](./assets/diagram.svg)

4. Click a different tool, then click the preset to recall it. Changes made in Tool Options affect the live tool.
5. Use the save-to-preset action to update a writable entry. Duplicate a read-only preset before editing it.
