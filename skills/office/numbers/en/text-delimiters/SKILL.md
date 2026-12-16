---
name: numbers-text-delimiters
title: "TEXTBEFORE and TEXTAFTER delimiters"
description: "Split at the first, last or pattern-defined boundary without a helper column."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["TEXTBEFORE", "TEXTAFTER", "REGEX", "IFERROR"]
sources:
  - title: "TEXTBEFORE function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffad3ecbbdca/web"
  - title: "TEXTAFTER function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa1190ffee5/web"
  - title: "REGEX function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffac65c37db4/web"
---

# TEXTBEFORE and TEXTAFTER delimiters

Split at the first, last or pattern-defined boundary without a helper column.

1. Select the result cell and enter `=TEXTBEFORE(A2,"-")`. For `AA-BB-CC` the default first occurrence returns `AA` and drops the delimiter.

2. Use `=TEXTAFTER(A2,"-")` to keep `BB-CC`. The search string can contain several characters, including surrounding spaces.

3. The third argument counts from the left for positive numbers and the right for negative numbers. `=TEXTAFTER(A2,"-",-1)` returns `CC`.

![Source → AA-BB-CC → 2 separators · Before → 1 → AA · After → −1 → CC](./assets/diagram.svg)

4. To isolate the middle field, use `=TEXTBEFORE(TEXTAFTER(A2,"-"),"-")`. For a variable delimiter use a pattern such as `=TEXTBEFORE(A2,REGEX("[0-9]+"))`.

5. A missing occurrence returns an error. Wrap the calculation in `=IFERROR(TEXTBEFORE(A2,"-"),A2)` to keep unsplit input on failure.
