---
name: pages-mac-automation
title: "Inspect Pages in Script Editor and Shortcuts"
description: "Discover installed automation commands and pass a Pages document through a Mac shortcut."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["AppleScript", "Script Editor", "Shortcuts", "Dictionary"]
sources:
  - title: "View an app’s scripting dictionary in Script Editor on Mac · Apple Support"
    url: "https://support.apple.com/guide/script-editor/view-an-apps-scripting-dictionary-scpedt1126/mac"
  - title: "Create a custom shortcut on Mac · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/create-a-custom-shortcut-apd84c576f8c/9.0/mac/26"
  - title: "Intro to word-processing and page layout documents in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/word-processing-or-page-layout-tan6129a1862/16.0/mac/1.0"
---

# Inspect Pages in Script Editor and Shortcuts

Discover installed automation commands and pass a Pages document through a Mac shortcut.

1. In Script Editor choose `Window > Library`, double-click Pages and set **Language** to AppleScript. If missing, add Pages to the library with +. Click a suite to inspect commands, classes and parameters.

2. With a Pages file open, create a script containing `tell application "Pages" to get name of front document`. Run with ⌘R. The result is the front document’s name, useful for confirming which file a command addresses.

3. Inspect `document` and `body text` before extracting text. Page layout uses text boxes, so reading only the body omits their content. A visible inspector control need not have a scripting command.

![Script Editor — Pages dictionary · AppleScript — Front document · Shortcuts — Action output](./assets/diagram.svg)

4. In Shortcuts click + and search actions for Pages. For a file-based shortcut, add **Select File** followed by **Open File**, with Pages as the app. Use the first action’s file result as input.

5. For dictionary commands, add **Run AppleScript** where available. Inside its supplied handler, read `input` and return the result to the next action. Use the editor’s run button to inspect that output.
