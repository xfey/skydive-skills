---
name: macos-shortcuts-dictionary-json
title: "Build typed dictionaries and parse JSON"
description: "Preserve numbers, booleans, arrays and nested objects through JSON conversion."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Dictionary", "JSON", "Get Dictionary from Input", "Array"]
sources:
  - title: "Dictionaries · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/dictionaries-apd43b69f337/7.0/mac/26"
  - title: "Intro to using JSON · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/intro-to-using-json-apd0f2e057df/7.0/mac/26"
  - title: "Parsing JSON · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/parsing-json-apdde2dfe749/7.0/mac/26"
---

# Build typed dictionaries and parse JSON

Preserve numbers, booleans, arrays and nested objects through JSON conversion.

1. Search for **Dictionary**, click **Add New Item** and choose a value type. Give each row a distinct key.

2. Choose **Number** for `2` and **Boolean** for true or false. Text values such as `"2"` keep their quotes in JSON.

3. Add a nested **Dictionary** for named fields or an **Array** for ordered items. Expand the row to add its children.

![Dictionary — count → 2 → Text — {"count":2} → Get Dictionary Value — count → 2](./assets/diagram.svg)

4. Insert the finished dictionary into **Text** to obtain JSON. Feeding a dictionary directly to another action preserves structured access.

5. Feed JSON or property-list text into **Get Dictionary from Input**. For a top-level JSON array, process its elements as a list before looking up individual keys.
