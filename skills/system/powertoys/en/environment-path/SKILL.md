---
name: powertoys-environment-path
title: "Edit and deduplicate Windows Path entries"
description: "Choose a variable scope, recognize equivalent paths and retain lookup order."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Environment Variables", "Path", "Remove duplicates"]
sources:
  - title: "Environment Variables · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/environment-variables"
---

# Edit and deduplicate Windows Path entries

Choose a variable scope, recognize equivalent paths and retain lookup order.

1. Open **PowerToys Settings > Environment Variables**. Enable **Open as administrator** for System edits. Without elevation, edit User or profile variables.

2. Launch the editor and locate **Path** in the intended scope. Choose **… > Edit** to see individual directory entries.

3. Select **Remove duplicates**. Matching ignores case, slash direction and trailing separators. Environment references are expanded for comparison.

![Reference — %SystemRoot% → Expanded — C:\Windows → Keep — First occurrence](./assets/diagram.svg)

4. If `%SystemRoot%` expands to `C:\Windows`, both spellings identify one folder. The first spelling survives and the remaining entries keep their relative order.

5. Save and inspect the evaluated Path at the top of **Applied variables**. A profile can contribute values that remain outside the list just edited.
