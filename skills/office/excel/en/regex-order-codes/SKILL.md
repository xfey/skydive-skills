---
name: excel-regex-order-codes
title: "REGEXEXTRACT, REGEXREPLACE and REGEXTEST for text cleanup"
description: "Control match boundaries, case sensitivity and capture mode before validating the normalized text."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [REGEXEXTRACT, REGEXREPLACE, REGEXTEST, PCRE2]
sources:
  - title: "REGEXEXTRACT Function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/regexextract-function"
  - title: "REGEXREPLACE Function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/regexreplace-function"
  - title: "REGEXTEST Function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/regextest-function"
  - title: "Excel REGEXEXTRACT function | Exceljet"
    url: "https://exceljet.net/functions/regexextract-function"
---

# REGEXEXTRACT, REGEXREPLACE and REGEXTEST for text cleanup

In Microsoft 365 the REGEX functions use PCRE2 patterns. For example, extract two ASCII letters followed by four digits, allowing one optional space or hyphen. Store source text in A2.

1. Store `(?<![A-Z0-9])[A-Z]{2}[- ]?[0-9]{4}(?![A-Z0-9])` as plain text in F1. The boundary tests exclude adjacent ASCII letters and digits.

2. In B2 use `=IFNA(REGEXEXTRACT(A2,$F$1,0,1),"")`. Return mode 0 gives the first match, 1 all matches and 2 capture groups from the first match. The final 1 ignores case.
3. In C2 use `=UPPER(REGEXREPLACE(B2,"[- ]",""))`. This removes separators only in the captured code.

![Boundary checks reject a fifth digit](./assets/regex-order-codes.svg)

4. Validate in D2 with `=REGEXTEST(C2,"^[A-Z]{2}[0-9]{4}$")`. Fill B:D down.

5. Enable `Data > Filter` and select **FALSE** in D to review unmatched notes. Keep the output as text to retain all four digits.
