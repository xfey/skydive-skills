---
name: macos-shortcuts-run-shortcut
title: "Run Shortcut with structured input and output"
description: "Call a reusable shortcut with named arguments and return a dictionary to its caller."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Dictionary", "Run Shortcut", "Stop and Output"]
sources:
  - title: "Use Repeat actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-repeat-actions-apdc11deb2c1/7.0/mac/26"
  - title: "Shortcut completion · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/shortcut-completion-apda9578f70f/7.0/mac/26"
  - title: "Dictionaries · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/dictionaries-apd43b69f337/7.0/mac/26"
---

# Run Shortcut with structured input and output

Call a reusable shortcut with named arguments and return a dictionary to its caller.

1. In the caller add **Dictionary** and create keys for the arguments. Give each value its intended type, such as Number or Text.

2. Add **Run Shortcut**, click the shortcut name and pick the callee. Expand the card and set **Input** to the dictionary token.

3. In the callee point **Get Dictionary Value** at **Shortcut Input**. Reuse that same token for each key to avoid reading the previous lookup.

![Dictionary — {value, unit} → Run Shortcut — Shortcut Input → Stop and Output — {result, unit}](./assets/diagram.svg)

4. Build the return dictionary and select it in **Stop and Output**. Local variable names in the two shortcuts are independent.

5. Back in the caller, use the **Run Shortcut** result as the dictionary for the next lookup. Calling the same shortcut from itself starts another invocation.
