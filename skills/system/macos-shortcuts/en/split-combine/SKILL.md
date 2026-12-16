---
name: macos-shortcuts-split-combine
title: "Split Text and Combine Text separators"
description: "Turn a string into list items and join them with a different delimiter."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Text", "Split Text", "Combine Text"]
sources:
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Use list actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-list-actions-apd4dcacc115/7.0/mac/26"
---

# Split Text and Combine Text separators

Turn a string into list items and join them with a different delimiter.

1. Add **Split Text**, click the separator and choose **New Lines**, **Spaces** or **Every Character** to define one list item.

2. For **Custom**, enter the actual separator. Splitting `A, B` on a comma alone leaves the space at the start of the second item.

3. Use **Get Item from List** to take one field or **Repeat with Each** to transform each item before joining.

![Text — A,B,C → Split Text — A   •   B   •   C → Combine Text — A / B / C](./assets/diagram.svg)

4. Add **Combine Text**, point it at the list and set the new separator. A custom ` / ` inserts a slash with spaces between adjacent values.

5. A literal split also divides commas inside quoted text. For a patterned boundary use **Match Text** to extract the fields that should survive.
