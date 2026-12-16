---
name: indesign-grep-styles
title: "Live GREP styles and match boundaries"
description: "Apply a character style to every live match within paragraphs using a particular style."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["GREP Style", "To Text", "Character Styles", "Lookahead"]
sources:
  - title: "Create GREP styles"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/create-grep-styles.html"
  - title: "Construct a GREP expression"
    url: "https://helpx.adobe.com/indesign/desktop/language-and-proofing/glyphs-characters-and-expressions/construct-a-grep-expression.html"
---

# Live GREP styles and match boundaries

A GREP style recalculates formatting as text changes. It stores a search expression and a character style without replacement text.

1. **Scope.** In `Window > Styles > Paragraph Styles`, edit the paragraph definition and choose **GREP Style > New GREP Style**. Under **Apply Style** choose a character style defining only the attributes to change.

2. **Match.** Enter `\d+(?=%)` in **To Text**. The digit pattern matches one or more digits. The positive lookahead requires a percent sign but leaves it outside the styled range.

![Positive lookahead · Digits before % · Include the sign · Optional decimal group](./assets/grep-styles.svg)

3. **Extend.** Use `\d+(?:\.\d+)?%` for integers or decimals including the sign. The optional group contains a literal dot and at least one digit. A full-width `％` requires its own alternative, such as `[%％]`.

4. **Edit.** Remove the sign and the match disappears. For overlapping rules give each character style distinct attributes. Use `Edit > Find/Change > GREP` for a one-time rewrite.
