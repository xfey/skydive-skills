---
name: powertoys-rename-counters
title: "Control PowerRename numbering and case"
description: "Set counter width, start and increment independently of text capitalization."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["PowerRename", "Enumerate items", "Text formatting"]
sources:
  - title: "PowerRename · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/powerrename"
---

# Control PowerRename numbering and case

Set counter width, start and increment independently of text capitalization.

1. Right-click selected files in Explorer and choose **Rename with PowerRename**. Select **Filename only** and turn on **Use regular expressions**.

2. Search for `^.+$` to replace each full stem. Turn on **Enumerate items** and enter `Item_${}` in **Replace with** for a counter starting at zero.

3. Use `Item_${padding=4;increment=2;start=10}` for four digits starting at ten and advancing by two per renamed item.

![Start — 0010 → Increment +2 — 0012 → Four digits — 0014](./assets/diagram.svg)

4. Use **Text formatting** for lowercase, uppercase, initial capitalization or every word capitalized. **Case sensitive** changes matching only.

5. Inspect the first and last included rows before applying. For random identifiers choose the random-value mode and insert `${ruuidv4}` in place of a sequence.
