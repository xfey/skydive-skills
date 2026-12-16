---
name: libreoffice-calc-standard-filter
title: "Standard Filter and pattern tests"
description: "Combine comparisons, exact text patterns and copy destinations."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Standard Filter", "Regular Expressions", "Criteria"]
sources:
  - title: "Applying Filters"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/filters.html"
  - title: "Options"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12040201.html"
---

# Standard Filter and pattern tests

Click in the data range and open `Data > More Filters > Standard Filter`.

1. Set the field, comparison and value for each condition. Use two tests on the same field for a bounded interval.

2. Join `>=10` and `<20` with **AND** for a half-open interval. **OR** keeps records passing either test.

![Field · AND · Result](./assets/calc-standard-filter.svg)

3. In options enable regular expressions and use equality with `^[A-Z]{2}[0-9]+$` for a full text pattern. Enable case sensitivity for uppercase only.

4. Set a copy destination to extract matches elsewhere. Without it, nonmatching rows are hidden in place.
