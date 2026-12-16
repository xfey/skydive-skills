---
name: macos-shortcuts-regex-replace
title: "Replace Text with regular expressions"
description: "Reorder captures, constrain matches to line boundaries and preserve unmatched text."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Replace Text", "Regular Expression", "Capture groups"]
sources:
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Test your actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/test-your-actions-apda75604f37/7.0/mac/26"
---

# Replace Text with regular expressions

Reorder captures, constrain matches to line boundaries and preserve unmatched text.

1. Search for **Replace Text**. Set the first field to the search expression, the second to the replacement and the final token to the source.

2. Expand the action and enable **Regular Expression**. With it off, parentheses and brackets are literal search characters.

3. Match `([A-Z]+)-([0-9]+)` and replace with `$2/$1`. This rewrites `AB-042` as `042/AB` and leaves surrounding text in place.

![Input — AB-042 → Replacement — $2/$1 → Output — 042/AB](./assets/diagram.svg)

4. Use `(?m)^` and `$` for line boundaries in multiline input. Use `\.` to search for an actual period in regex mode.

5. Leave the replacement empty to delete every matching span. Compare the input and result in **Quick Look** before feeding the output to another replacement.
