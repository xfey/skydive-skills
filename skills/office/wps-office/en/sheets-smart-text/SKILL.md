---
name: wps-office-sheets-smart-text
title: "Smart Toolbox text extraction and insertion"
description: "Keep character classes, extract substrings and add text at a fixed position."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Keep digits", "Remove digits", "Insert text", "Smart Toolbox"]
sources:
  - title: "WPS Sheets Keep/Extract Text Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459915397025793-wps-sheets-keep-extract-text-feature-user-guide"
  - title: "WPS Sheets Batch Insert Text into Cells Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459953883959298-wps-sheets-batch-insert-text-into-cells-feature-user-guide"
  - title: "WPS Sheets for Mac: Guide to Retaining and Extracting Text Features"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117806146088120322-wps-sheets-for-mac-guide-to-retaining-and-extracting-text-features"
  - title: "ET Smart Toolbox User Guide"
    url: "https://help.wps.com/c/wps-member-services-features/2100068835434491906-et-smart-toolbox-user-guide"
---

# Smart Toolbox text extraction and insertion

In Spreadsheets select the cells, then open `Member Exclusive > Smart Toolbox` (also labeled **Premium > Smart Toolbox**). On the new tab open **Text**. The batch commands require membership.

1. **Keep Content** extracts only the chosen class, such as digits. **Remove Content** deletes that class and retains the rest.

2. Use **Extract Text from Beginning** or **Extract Text from End** for a fixed count. For a middle segment set the starting position and length.

![Keep digits · Remove digits · Insert text](./assets/sheets-smart-text.svg)

3. Open `Insert > Insert Text` to add a prefix, an internal separator or a suffix across the selected range.

4. These operations rewrite cell contents. Keep a source column alongside the results if subsequent passes need the original character positions.
