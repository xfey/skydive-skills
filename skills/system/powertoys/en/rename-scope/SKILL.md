---
name: powertoys-rename-scope
title: "Scope a PowerRename batch and undo changes"
description: "Restrict replacements to selected rows, file stems or extensions before applying them."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["PowerRename", "Preview", "Extension"]
sources:
  - title: "PowerRename · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/powerrename"
---

# Scope a PowerRename batch and undo changes

Restrict replacements to selected rows, file stems or extensions before applying them.

1. Select items in File Explorer and right-click **Rename with PowerRename**. Set **Include files**, **Include folders** and **Include subfolders** independently.

2. Choose **Apply to > Filename only** to preserve the suffix. **Extension only** edits the suffix alone. Changing an extension does not convert file contents.

3. Enter **Search for** and **Replace with**. Enable **Case sensitive** to distinguish letter case. **Match all occurrences** replaces every instance within each name.

![Original — txt.txt → Filename only — new.txt → Extension only — txt.new](./assets/diagram.svg)

4. Compare original and renamed columns. Clear individual checkboxes to exclude rows even when the search matches. Resolve duplicate outputs before **Apply**.

5. Immediately after the batch, return to the same Explorer window and press **Ctrl+Z** for **Undo Rename**. A later file operation can take its place in the undo history.
