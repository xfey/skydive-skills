---
name: wps-office-sheets-validation
title: "Drop-down sources and invalid data circles"
description: "Constrain entries, choose alert severity and find violations already present."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Validation", "Source", "Allowed", "Invalid"]
sources:
  - title: "WPS Sheets Dropdown List User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459914361032706-wps-sheets-dropdown-list-user-guide"
  - title: "WPS Sheets Data Validation Usage Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459956807389186-wps-sheets-data-validation-usage-guide"
  - title: "WPS Sheets Data Validation Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2120358286883373058-wps-sheets-data-validation-guide-for-mac"
---

# Drop-down sources and invalid data circles

In Spreadsheets select the input range and choose `Data > Dropdown List`. Add options with **+** or select a prepared column of choices.

1. For a referenced list open `Data > Validation`, allow **List** and set the source to `=$H$2:$H$8`. Absolute references keep the same choices when copying.

2. Enable the drop-down arrow and set an input message. A stop alert blocks invalid typing, while Warning or Information can allow an override.

![Source · Allowed · Invalid](./assets/sheets-validation.svg)

3. Use `Data > Validation > Circle Invalid Data` for existing or pasted entries that violate the current rule.

4. **Clear Validation Circles** removes marks. **Clear All** in the validation dialog removes the selected cells’ rules and retains their values.
