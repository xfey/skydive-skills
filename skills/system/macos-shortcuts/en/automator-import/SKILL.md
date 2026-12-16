---
name: macos-shortcuts-automator-import
title: "Import and inspect Automator workflows"
description: "Convert a .workflow file and locate actions that need a native replacement."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Automator", "Open With", "Show Info"]
sources:
  - title: "Import shortcuts · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/import-shortcuts-apd02bffbaac/7.0/mac/26"
  - title: "Action connections · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/action-connections-apda850ab0e1/7.0/mac/26"
  - title: "Test your actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/test-your-actions-apda75604f37/7.0/mac/26"
---

# Import and inspect Automator workflows

Convert a .workflow file and locate actions that need a native replacement.

1. In Finder, Control-click a `.workflow` file and choose `Open With > Shortcuts`. This explicitly chooses the converter even when Automator owns the file type.

2. Alternatively drag the workflow into the main Shortcuts window or onto its Dock icon. A successful conversion adds a shortcut to the collection.

3. If an alert names an unsupported action, locate that step in Automator. Search the Shortcuts action library for the same operation by verb or app.

![Automator — .workflow → Open With — Shortcuts → Show Info — Input + output](./assets/diagram.svg)

4. Double-click the converted shortcut. At a changed connection, Control-click the action icon and choose **Show Info** to compare accepted types.

5. For a former Finder service, open **Details**, enable **Use as Quick Action** and check **Finder** and the accepted file types before invoking it on a selection.
