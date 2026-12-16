---
name: libreoffice-calc-regex
title: "REGEX extraction and replacement"
description: "Use ICU patterns explicitly and distinguish criteria search settings."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "REGEX", "Regular Expressions", "Wildcards"]
sources:
  - title: "REGEX Function"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/func_regex.html"
  - title: "Calculate"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/optionen/01060500.html"
  - title: "List of Regular Expressions"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/02100001.html"
---

# REGEX extraction and replacement

Choose `Insert > Function` and select `REGEX` or enter the expression directly in a Calc cell.

1. `=REGEX(A2;"[0-9]+")` extracts the first digit run. A failed extraction returns `#N/A`.

2. `=REGEX(A2;"([0-9]+)-([0-9]+)";"$2/$1")` swaps capture groups. A failed replacement leaves the original text unchanged.

![Extract · Replace · Flag g](./assets/calc-regex.svg)

3. Add `"g"` as the fourth argument to replace every match, as in `=REGEX(A2;"\s+";" ";"g")` for whitespace runs.

4. For criteria in functions such as COUNTIF, choose regular expressions or wildcards under `LibreOffice > Preferences` (`Tools > Options`), `LibreOffice Calc > Calculate`. REGEX uses patterns independently.
