---
name: indesign-grep-find-change
title: "GREP Find/Change, capture groups and format-only edits"
description: "Reorder captured text, isolate matches with lookarounds and preserve characters during formatting changes."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Find/Change", "GREP", "Capture Groups", "Lookbehind", "Change Format"]
sources:
  - title: "Construct a GREP expression"
    url: "https://helpx.adobe.com/indesign/desktop/language-and-proofing/glyphs-characters-and-expressions/construct-a-grep-expression.html"
  - title: "Find and replace with text patterns (GREP)"
    url: "https://helpx.adobe.com/indesign/desktop/language-and-proofing/glyphs-characters-and-expressions/find-and-replace-with-text-patterns-grep.html"
  - title: "Find and replace text styles"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/find-and-replace-text-styles.html"
  - title: "Save and manage find and replace queries"
    url: "https://helpx.adobe.com/indesign/desktop/language-and-proofing/glyphs-characters-and-expressions/save-and-manage-find-and-replace-queries.html"
  - title: "Search options to find and replace"
    url: "https://helpx.adobe.com/indesign/desktop/get-started/settings-and-preferences/search-scope-options.html"
---

# GREP Find/Change, capture groups and format-only edits

Find/Change applies a one-time edit within the chosen scope. Its search and replacement fields use different syntax.

1. **Scope.** Press `⌘F` (`Ctrl+F`) for `Edit > Find/Change > GREP`. Search a Selection, the entire Story (including overset) or the Document. Enable parent pages and footnotes separately. Clear old Find Format and Change Format criteria before a text-only query.

2. **Capture.** Enter `(\d+)/(\d+)` in **Find what** and `$2–$1` in **Change to**. Parentheses number groups from the left. `12/34` becomes `34–12`. `$0` retains the entire match.

![Capture groups · Parentheses assign $1 and $2 · Change to · Reverse the group order](./assets/grep-find-change.svg)

3. **Boundaries.** `(?<=\[)\d+(?=\])` matches digits inside square brackets. The fixed-length lookbehind and lookahead test the brackets without selecting them.

4. **Formatting.** Keep `$0` and set **Change Format** for a pattern. To replace one style everywhere, leave both text fields empty and specify Find Format and Change Format. Use **Find Next**, then **Change/Find** or **Change All**. Save reusable criteria as a query.
