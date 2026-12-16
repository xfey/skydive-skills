---
name: numbers-regex-extraction
title: "REGEX conditions and capture groups"
description: "Match ICU patterns and extract a specific occurrence or a subgroup from text."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["REGEX", "REGEX.EXTRACT", "ICU", "Capture Groups"]
sources:
  - title: "REGEX function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffac65c37db4/web"
  - title: "REGEX.EXTRACT function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffae63e7fd1f/web"
---

# REGEX conditions and capture groups

Match ICU patterns and extract a specific occurrence or a subgroup from text.

1. Type `=` and search for **REGEX** in the Functions Browser. Use it as a condition or search pattern inside another function. Alone it returns the pattern text.

2. `=COUNTIF(A2:A30,REGEX("^AB-[0-9]+$",FALSE))` counts complete codes. Anchors mark the start and end, and FALSE ignores case. The default is case-sensitive.

3. For direct extraction use `=REGEX.EXTRACT(A2,"[A-Z]+-([0-9]+)",-1,1)`. From `AB-12 CD-34` it returns the captured digits `34`.

![Input → AB-12 CD-34 → 2 matches · Occurrence → −1 → CD-34 · Group → 1 → 34](./assets/diagram.svg)

4. The third argument selects the match. Omit it for the first, use −1 for the last or 0 for all matches as an array. Reserve adjacent output cells for a spill.

5. The fourth argument selects the parenthesized group. Omit it to return the complete match. Use ICU pattern syntax and keep the expression in straight quotes.
