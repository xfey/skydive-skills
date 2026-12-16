---
name: powertoys-registry-preview
title: "Inspect and edit REG files with Registry Preview"
description: "Follow keys and values in the tree and distinguish file edits from registry writes."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Registry Preview", "REG files", "Registry Editor"]
sources:
  - title: "Registry Preview · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/registry-preview"
---

# Inspect and edit REG files with Registry Preview

Follow keys and values in the tree and distinguish file edits from registry writes.

1. Enable **PowerToys Settings > Registry Preview**. Right-click a `.reg` file in Explorer and select **Show more options > Preview**. The file limit is 10 MB.

2. Select a key in the tree to show its listed values below. The tree reflects the open file and updates as you edit its text.

3. Use **Edit** to open the file in Notepad. After saving external changes, select **Reload** to reread the file.

![File — .reg ≤ 10 MB → Tree — Keys and values → Open key — Registry Editor](./assets/diagram.svg)

4. Choose **Open key** to navigate Registry Editor to the highlighted location and compare its current values with those in the file.

5. **Write to registry** imports the previewed data after Windows confirmation. Selecting one key in the tree does not restrict the import to that key.
