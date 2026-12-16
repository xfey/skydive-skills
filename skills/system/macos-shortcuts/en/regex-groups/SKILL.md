---
name: macos-shortcuts-regex-groups
title: "Match Text and numbered capture groups"
description: "Keep match objects intact until Get Group from Matched Text extracts a capture."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Match Text", "Get Group from Matched Text", "Regex"]
sources:
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Use Repeat actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-repeat-actions-apdc11deb2c1/7.0/mac/26"
  - title: "Navigate the action list · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/navigate-the-action-list-apdc33e4f4da/7.0/mac/26"
---

# Match Text and numbered capture groups

Keep match objects intact until Get Group from Matched Text extracts a capture.

1. Search for **Match Text**. Enter `([A-Z]+)-([0-9]+)` in the pattern field without slash delimiters and bind the source text.

2. Enable case sensitivity to limit the first group to uppercase letters. The pattern returns a whole match such as `ID-042` for each occurrence.

3. Add **Get Group from Matched Text** and point it directly at the matches. Converting the matches to plain text first loses their capture information.

![Match Text — ID-042 · Group 1 — ID · Group 2 — 042](./assets/diagram.svg)

4. Group 1 gives `ID` and group 2 gives `042`. Use `(?:…)` for grouping that should not consume a capture number.

5. For multiple matches, pass **Repeat Item** to the group action inside **Repeat with Each**. Keep digits as text to retain leading zeros.
