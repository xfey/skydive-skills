---
name: gimp-action-search
title: "Action search and shortcut assignment"
description: "Find hidden GEGL operations and bind frequently used commands."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Search and Run a Command", "Search Actions", "GEGL", "Keyboard Shortcuts", "Workspace"]
sources:
  - title: "GIMP 3.0 — Search and Run a Command"
    url: "https://docs.gimp.org/3.0/en/gimp-help-search-and-run.html"
  - title: "GIMP 3.0 — Keyboard Shortcuts"
    url: "https://docs.gimp.org/3.0/en/gimp-edit-keyboard-shortcuts.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# Action search and shortcut assignment

Search runs actions in the current image context. The shortcut editor changes future keystrokes.

`Help > Search and Run a Command` · **/**

1. Give the canvas focus first. A text box otherwise receives the slash.
2. Type part of the action name. In 3.0 the results include menu locations and installed GEGL operations.
3. Highlight a match and press **Enter**. A disabled action still needs a compatible target, such as a single pixel layer.

![Keyword · Menu path · Key binding](./assets/diagram.svg)

4. Open `GIMP > Keyboard Shortcuts` (Windows/Linux `Edit > Keyboard Shortcuts`), filter by name and click the shortcut cell. Press the new chord and review any conflict.
5. Use **Backspace** on the selected shortcut to clear it. Keep single-letter bindings available for tool switching.
