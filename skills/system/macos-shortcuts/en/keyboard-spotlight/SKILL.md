---
name: macos-shortcuts-keyboard-spotlight
title: "Global keyboard shortcuts and Spotlight actions"
description: "Assign or remove a system-wide key combination and launch by name."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Add Keyboard Shortcut", "Run with", "Spotlight"]
sources:
  - title: "Run a shortcut from another app · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/launch-a-shortcut-from-another-app-apd163eb9f95/7.0/mac/26"
  - title: "Run a shortcut from Spotlight · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/run-a-shortcut-from-spotlight-apd8d2af91df/mac"
  - title: "Limit the input for a shortcut · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/limit-the-input-for-a-shortcut-apd8195f96d6/7.0/mac/26"
---

# Global keyboard shortcuts and Spotlight actions

Assign or remove a system-wide key combination and launch by name.

1. Double-click a shortcut, open the info button and click `Details > Add Keyboard Shortcut`. Press the combination once in the recording field.

2. Invoke it in the target app. Reserved macOS combinations take precedence. If an app intercepts the keys, record another combination.

3. Click the **Run with** field and press Delete to remove the binding while keeping the shortcut.

![Add Keyboard Shortcut — Record keys · Run with — Delete to clear · Spotlight — ⌘ Space   →   ⌘3](./assets/diagram.svg)

4. Press `⌘Space`, enter the shortcut’s name, select its result and press Return. On macOS Tahoe, `⌘3` in Spotlight narrows results to actions.

5. If the shortcut expects a selection, set **If there’s no input** to **Ask For** so a launch by name can request the missing value.
