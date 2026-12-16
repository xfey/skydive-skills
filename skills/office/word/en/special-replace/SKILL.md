---
name: word-special-replace
title: "Special characters, clipboard content and matched text"
description: "Distinguish paragraph breaks, line breaks and inline graphics and reuse the entire match or Clipboard in a replacement."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Special", "Paragraph mark", "Manual line break", "Clipboard", "Replace All"]
sources:
  - title: "Find and replace text in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/training/find-and-replace-text-in-word"
  - title: "Finding and replacing characters using wildcards"
    url: "https://wordmvp.com/FAQs/General/UsingWildcards.htm"
---

# Special characters, clipboard content and matched text

The **Special** menu changes with the active box and wildcard mode. Search codes and replacement codes have different roles.

1. Open `Edit > Find > Advanced Find and Replace > Replace` (Windows `Ctrl+H > More`). Expand the options, turn off **Use wildcards** and clear prior formatting in both boxes.

2. Find `^l` (lowercase L) and replace with `^p` to convert manual line breaks to paragraphs. Find `^p^p` and replace with `^p` to collapse pairs of adjacent paragraph marks.

![Find and replacement codes with wildcards off](./assets/special-replace.svg)

3. Use `^t` for a tab and `^g` to find inline graphics. In **Replace with**, `^&` reinserts the entire match. For instance `(^&)` wraps each hit in parentheses.

4. Copy formatted text or an inline image and use `^c` as replacement where **Clipboard Contents** is available. With wildcards on, find a paragraph mark using `^13` and insert one using `^p`.
