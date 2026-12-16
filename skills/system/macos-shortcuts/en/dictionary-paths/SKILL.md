---
name: macos-shortcuts-dictionary-paths
title: "Nested keys and Set Dictionary Value"
description: "Read a dotted key path and propagate a modified child dictionary back to its parent."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Get Dictionary Value", "Set Dictionary Value", "Dot notation"]
sources:
  - title: "Get Dictionary Value action · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/get-dictionary-value-action-apdf01294032/7.0/mac/26"
  - title: "Handling lists · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/handling-lists-apd9ba41d21b/7.0/mac/26"
  - title: "Dictionaries · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/dictionaries-apd43b69f337/7.0/mac/26"
---

# Nested keys and Set Dictionary Value

Read a dotted key path and propagate a modified child dictionary back to its parent.

1. Add **Get Dictionary Value** after a dictionary. Select **Value** and enter `address.geo.lat` to descend through three named fields.

2. Switch to **All Keys** to inspect spelling and case at one level. **All Values** returns that level’s values without their keys.

3. If a field contains an array, retrieve it first. Use **Get Item from List** or **Repeat with Each** and read the key on each object.

![Get Dictionary Value — address.geo → Set Dictionary Value — lat → 31 → Rebuild parent keys — geo → address](./assets/diagram.svg)

4. To edit a nested field, retrieve `address.geo`, then use **Set Dictionary Value** with key `lat`, the new number and that child as the dictionary.

5. Use the returned dictionary as the new `geo` in `address`, then replace `address` in the root. Read the final action’s result to see the change.
