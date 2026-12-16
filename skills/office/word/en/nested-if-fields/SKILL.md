---
name: word-nested-if-fields
title: "Nested IF fields and conditional page text"
description: "Compare live field results and return different text for the final page of a continuous page sequence."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["IF field", "PAGE", "NUMPAGES", "Nested fields"]
sources:
  - title: "Field codes: IF field | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/field-codes-if-field"
  - title: "Insert, edit, and view fields in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/insert-edit-and-view-fields-in-word"
  - title: "Using Fields in Microsoft Word - a Tutorial in the Intermediate Users' Guide to Microsoft Word"
    url: "https://www.addbalance.com/usersguide/fields.htm"
---

# Nested IF fields and conditional page text

An **IF** field evaluates two expressions and displays one of two results. Nested fields supply current values when Word recalculates.

1. Double-click the footer. Press `⌘F9` (`Ctrl+F9`) to create the outer field. Type `IF` followed by a space and use the same shortcut for each inner field.

2. Construct `{ IF { PAGE } = { NUMPAGES } "End" "Continued" }`. Keep spaces on both sides of the operator. Use `""` for an empty result.

![IF compares PAGE with NUMPAGES](./assets/nested-if-fields.svg)

3. Press `⌥F9` (`Alt+F9`) to switch all codes and results. Select the complete outer field and press `F9`. In Print Layout each page uses its own PAGE result.

4. This comparison assumes numbering starts at 1 and never restarts. To test a section that restarts at 1, replace NUMPAGES with SECTIONPAGES and confine the field to that section’s unlinked footer.
