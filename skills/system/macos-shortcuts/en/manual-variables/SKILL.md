---
name: macos-shortcuts-manual-variables
title: "Set Variable and Add to Variable across loops"
description: "Decide when to overwrite one value, accumulate items or reuse a Magic Variable."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Set Variable", "Add to Variable", "Magic Variable"]
sources:
  - title: "Variable types · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/variable-types-apdd2b316022/7.0/mac/26"
  - title: "Use variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-variables-apdd02c2780c/7.0/mac/26"
  - title: "Use Repeat actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-repeat-actions-apdc11deb2c1/7.0/mac/26"
---

# Set Variable and Add to Variable across loops

Decide when to overwrite one value, accumulate items or reuse a Magic Variable.

1. Search the action library for **Set Variable**. Enter a **Variable Name** and click the final parameter to replace its default input if needed.

2. Set the same name again to overwrite it. A later reference reads the value assigned along the path that actually ran.

3. Choose **Add to Variable** and select the same variable to append in order. Two successive values A and B form an ordered list.

![Set Variable — A → Add to Variable — A, B → Set Variable — C](./assets/diagram.svg)

4. Place initialization before **Repeat with Each** and append inside the loop. Setting the variable anew inside each pass discards earlier entries.

5. For an unchanged result, use `Insert Variable > Select Variable` and pick the source token. Both kinds of variables belong to the current run.
