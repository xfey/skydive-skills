---
name: github-web-symbols
title: "Symbols, definitions and references"
description: "Trace a call to its definition and locate other uses in the repository."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Symbols", "Definition", "References"]
sources:
  - title: "GitHub Docs · Navigating code on GitHub"
    url: "https://docs.github.com/en/repositories/working-with-files/using-files/navigating-code-on-github"
  - title: "GitHub Docs · Keyboard shortcuts"
    url: "https://docs.github.com/en/get-started/accessibility/keyboard-shortcuts"
---

# Symbols, definitions and references

1. Open **Code → file** and click the code-square icon above the content to show **Symbols**. Search the list for a class or function.

2. Hover a name in the source. Click a highlighted call and choose a location under **Definition** to jump to the declaration.

3. With the cursor on a symbol, **⌘Enter** (**Ctrl+Enter** on Windows/Linux) highlights occurrences and focuses the symbol in the pane.

![parse() → Call site · Definition → Function body · References → Other callers](./assets/symbols.svg)

4. Use the chevrons to cycle through references or click a specific entry under **In this file**.

5. Choose **Search for this symbol in this repository** to widen the search. **All Symbols** restores the file outline.

6. Navigation depends on language support. For ambiguous names check the path and signature. A `symbol:parse` search returns definitions only.
