---
name: macos-shortcuts-sign-shortcut
title: "Sign exported .shortcut files in Terminal"
description: "Choose a signing mode and write a separate signed file for import."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["File > Export", "shortcuts sign", ".shortcut"]
sources:
  - title: "Run shortcuts from the command line · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/run-shortcuts-from-the-command-line-apd455c82f02/7.0/mac/26"
  - title: "Share shortcuts · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/share-shortcuts-apdf01f8c054/7.0/mac/26"
  - title: "Import shortcuts · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/import-shortcuts-apd02bffbaac/7.0/mac/26"
---

# Sign exported .shortcut files in Terminal

Choose a signing mode and write a separate signed file for import.

1. Select a shortcut in the library and choose `File > Export` to obtain a `.shortcut` file. The signing command takes a file path as input.

2. In Terminal, run `shortcuts sign --mode anyone --input "A.shortcut" --output "B.shortcut"` from the export folder, substituting the actual names.

3. The `anyone` mode permits general import. Apple receives a copy for validation. Use a distinct output path to preserve the input.

![File › Export — A.shortcut → shortcuts sign — --mode anyone → Output — B.shortcut](./assets/diagram.svg)

4. Switch to `--mode people-who-know-me` for recipients who have you in Contacts. This mode includes the signer’s contact details.

5. Double-click the output in Finder to open the import preview. After changing the source workflow, export the revised version before signing again.
