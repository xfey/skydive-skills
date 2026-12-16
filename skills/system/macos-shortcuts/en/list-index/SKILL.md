---
name: macos-shortcuts-list-index
title: "List construction, one-based indices and ranges"
description: "Preserve mixed objects and extract one item or an inclusive slice automatically."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["List", "Get Item from List", "Item at Index", "Items in Range"]
sources:
  - title: "Use list actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-list-actions-apd4dcacc115/7.0/mac/26"
  - title: "Use Repeat actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-repeat-actions-apdc11deb2c1/7.0/mac/26"
---

# List construction, one-based indices and ranges

Preserve mixed objects and extract one item or an inclusive slice automatically.

1. Add **List** from the action library. Use one row per item and place a file or image variable alone on a row to retain its type.

2. Text around a token converts the row to text. Place **Quick Look** after the list to page through the objects in order.

3. Add **Get Item from List**. Click **First Item** to choose **Last Item** or **Random Item** without entering an index.

![List — A   B   C   D · Index — 2 → B · Range — 2 … 4 → B C D](./assets/diagram.svg)

4. Choose **Item at Index** for a position. Index 1 means the first row. A loop’s **Repeat Index** uses the same numbering.

5. Choose **Items in Range** and enter both endpoints. Positions 2 through 4 return three items. Use **Count** to bound a variable end index.
