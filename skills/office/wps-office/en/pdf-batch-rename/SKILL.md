---
name: wps-office-pdf-batch-rename
title: "Batch rename rules and numbered sequences"
description: "Chain character rules and control start, padding and increment across files."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS PDF", "Batch Rename", "Initial value", "Digits", "Increment"]
sources:
  - title: "Guide to Using Batch Rename Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-editing-collaboration/2080534328248651778-guide-to-using-batch-rename-feature-in-wps-pdf"
  - title: "WPS PDF批量重命名功能使用指南"
    url: "https://help.wps.cn/c/pdf-bjyxz/2080534328248651778"
---

# Batch rename rules and numbered sequences

On the Windows PDF ribbon choose `Tools > Batch Rename`. This tool accepts PDFs and images. Mac editions without the command can rename files in Finder separately.

1. Under **Replace** enter the search and replacement strings. Use **Add Rule** for more passes. Each rule receives the result of the preceding one.

2. Under **Insert** set a prefix or suffix. The delete options remove specified characters or a character class such as all digits.

![Initial value · Digits · Increment](./assets/pdf-batch-rename.svg)

3. Under **Custom** set a common name. Initial value 5, three digits and increment 2 yield 005, 007, 009. Place the number before or after the name.

4. Check for duplicate results before **Rename**. **Save as Copy** preserves originals, while **Overwrite Original File** changes the original set.
