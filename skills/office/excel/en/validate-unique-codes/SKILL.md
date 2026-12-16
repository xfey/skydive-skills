---
name: excel-validate-unique-codes
title: "Custom Data Validation for fixed-length unique identifiers"
description: "Combine a formula rule and Stop alert, then audit pasted values that may bypass validation."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Data Validation, COUNTIF, unique codes, Stop]
sources:
  - title: "Apply data validation to cells | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/apply-data-validation-to-cells"
  - title: "Data validation unique values only - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/data-validation-unique-values-only"
---

# Custom Data Validation for fixed-length unique identifiers

A custom validation rule must return TRUE for valid input. The example accepts unique six-digit text codes in A2:A500, including leading zeros.

1. Select A2:A500 from A2. Set `Home > Number Format > Text` before typing any codes.

2. Choose `Data > Data Validation > Settings` and set **Allow** to **Custom**. Leave **Ignore blank** on for unused rows.
3. Use `=IFERROR(AND(ISTEXT(A2),LEN(A2)=6,TEXT(--A2,"000000")=A2,COUNTIF($A$2:$A$500,A2)=1),FALSE)`. Only the current row reference moves.

![Length, digit pattern and uniqueness must all pass](./assets/validate-unique-codes.svg)

4. On **Error Alert** enable the alert and select **Stop**. Enter a message such as “Enter a unique six-digit ID”. Test `001279` twice.

5. Pasting can bypass validation. Use the same formula in B2 with `A2` as the input, fill down and filter FALSE on occupied rows to audit imports.
