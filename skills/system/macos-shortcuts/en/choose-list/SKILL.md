---
name: macos-shortcuts-choose-list
title: "Choose from List with multiple selection"
description: "Start with everything checked and return the selected objects or dictionary values."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Choose from List", "Select Multiple", "Select All Initially"]
sources:
  - title: "Use list actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-list-actions-apd4dcacc115/7.0/mac/26"
  - title: "Dictionaries · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/dictionaries-apd43b69f337/7.0/mac/26"
---

# Choose from List with multiple selection

Start with everything checked and return the selected objects or dictionary values.

1. Drag **Choose from List** below the source list. Click its input to select the original objects if a text preview intervenes.

2. Expand the action and enter a prompt. By default one click chooses a single object and passes it forward.

3. Turn on **Select Multiple** to reveal **Select All Initially**. Enable both to let the user deselect exclusions before clicking **Done**.

![Select Multiple — A   B   C → Select All Initially — ✓ A   ✓ B   ✓ C → Done — ✓ A       ✓ C](./assets/diagram.svg)

4. Supply a **Dictionary** to show its keys as labels. Selecting a key returns its associated value, which may itself be a list.

5. Use **Repeat with Each** on the chosen items for per-item processing. To customize file labels upstream use **Set Name** before the picker.
