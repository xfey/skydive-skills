---
name: libreoffice-writer-regex
title: "Regular expressions in Find and Replace"
description: "Distinguish manual line breaks, paragraph boundaries and replacement groups."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Find and Replace", "Regular Expressions", "Capture Groups"]
sources:
  - title: "Using Regular Expressions in Text Searches"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/search_regexp.html"
  - title: "List of Regular Expressions"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/02100001.html"
  - title: "Shortcut Keys for LibreOffice Writer"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/04/01020000.html"
---

# Regular expressions in Find and Replace

Press `⌘⌥F` (`Ctrl+H`) for `Edit > Find and Replace`, expand the other options and enable **Regular expressions**.

1. In Find, `\n` matches a manual line break (`Shift+Return`). A lone `$` can match a paragraph break. `^$` selects empty paragraphs.

2. In Replace, `\n` inserts a paragraph break. Finding `\n` and replacing with `\n` thus converts soft breaks into paragraphs.

![Find \n · Replace \n · Groups](./assets/writer-regex.svg)

3. Use `&` in the replacement to repeat the whole match. For `([0-9]+)-([0-9]+)`, `$2/$1` swaps the two captured runs.

4. Limit the operation to the selection when appropriate. Ordinary character patterns do not span separate Writer paragraphs.
