---
name: powertoys-rename-regex
title: "Reorder PowerRename regex capture groups"
description: "Anchor a match, reference numbered groups and keep the extension intact."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["PowerRename", "Regular expressions", "Capture groups"]
sources:
  - title: "PowerRename · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/powerrename"
---

# Reorder PowerRename regex capture groups

Anchor a match, reference numbered groups and keep the extension intact.

1. In Explorer choose **Rename with PowerRename > Apply to > Filename only**. Enable **Use regular expressions** and **Match all occurrences** for capture substitutions.

2. In **Search for**, enter `^([A-Za-z]+)-(\d+)$`. The anchors require the entire stem to contain letters, a hyphen and digits.

3. Set **Replace with** to `$2_$1`. Parentheses number captures from left to right. `$1` keeps the letters and `$2` keeps all digits, including leading zeros.

![Input — AB-042.png → Replacement — $2_$1 → Preview — 042_AB.png](./assets/diagram.svg)

4. When matching a full filename, escape a literal period as `\.`. An unescaped dot can consume any single character.

5. Preview the output before **Apply**. For extended syntax check **PowerToys Settings > PowerRename > Use Boost library**, since engine choice changes supported expressions.
