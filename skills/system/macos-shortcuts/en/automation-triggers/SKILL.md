---
name: macos-shortcuts-automation-triggers
title: "Time, app and device triggers in macOS Tahoe"
description: "Pair an event with an existing shortcut and choose when it needs confirmation."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Automation", "Time of Day", "App", "Run Immediately"]
sources:
  - title: "macOS Tahoe 26 makes the Mac more capable, productive, and intelligent than ever · Apple Newsroom"
    url: "https://www.apple.com/newsroom/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/"
  - title: "Add automations · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/add-automations-apdfbdbd7123/mac"
  - title: "Intro to automation shortcuts · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/intro-to-automation-shortcuts-apd690170742/mac"
---

# Time, app and device triggers in macOS Tahoe

Pair an event with an existing shortcut and choose when it needs confirmation.

1. In macOS Tahoe open **Automation** in the sidebar and click **+** to create an automation. Other triggers include connecting a display and adding a file to a folder.

2. For **Time of Day**, set the time and repeat schedule. For **App**, choose the app and whether opening or closing it should trigger the run.

3. Choose **Run After Confirmation** for a notification first or **Run Immediately** where available. Interactive actions can still pause execution.

![Time of Day — Time + repeat → App — Open or close → Run Immediately — No trigger prompt](./assets/diagram.svg)

4. Select an existing shortcut or add **Run Shortcut** in the automation editor and choose its target. Keep the reusable steps in that target.

5. Reopen the automation to edit its event or disable it. Check activation on each Mac separately even when the shortcut syncs through iCloud.
