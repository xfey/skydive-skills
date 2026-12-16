---
name: word-wildcard-groups
title: "Wildcard groups, repetition and replacement order"
description: "Capture variable-length text with Word wildcards and rebuild each match from numbered groups."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Use wildcards", "Capture groups", "Backreferences", "Character ranges"]
sources:
  - title: "Find and replace text in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/training/find-and-replace-text-in-word"
  - title: "Finding and replacing characters using wildcards"
    url: "https://wordmvp.com/FAQs/General/UsingWildcards.htm"
---

# Wildcard groups, repetition and replacement order

**Use wildcards** changes the meaning of punctuation in **Find what**. Parentheses number captures from the left, starting at 1.

1. Open `Edit > Find > Advanced Find and Replace` on Mac and expand the dialog (Windows `Ctrl+H > More`). Choose **Replace** and select **Use wildcards**.

2. `[0-9]` matches one digit, `[!0-9]` one non-digit. `{n,m}` limits repetitions of the preceding item, `@` means one or more. Use `\?` for a literal question mark.

![Replace with \3/\2/\1 · 2026-12-08 → 08/12/2026](./assets/wildcard-groups.svg)

3. Find `([0-9]{4})-([0-9]{1,2})-([0-9]{1,2})`. Set **Replace with** to `\3/\2/\1`. The first group supplies the year, and the third supplies the day.

4. Use **Find Next** to inspect boundaries. Add `<` and `>` around the pattern for word boundaries. For example, `2026-12-08` becomes `08/12/2026`. The pattern checks digit counts only. A locale using semicolons for list separators may require `{1;2}`.
