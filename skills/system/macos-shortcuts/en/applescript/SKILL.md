---
name: macos-shortcuts-applescript
title: "Run AppleScript with input lists and records"
description: "Read the action’s input list and expose an AppleScript record as a dictionary."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Run AppleScript", "Records", "Dictionary", "Automation"]
sources:
  - title: "Advanced Shortcuts settings · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/advanced-shortcuts-settings-apdfeb05586f/7.0/mac/26"
  - title: "What’s new in Shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/101583"
  - title: "Dictionaries · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/dictionaries-apd43b69f337/7.0/mac/26"
---

# Run AppleScript with input lists and records

Read the action’s input list and expose an AppleScript record as a dictionary.

1. Enable `Shortcuts > Settings > Advanced > Allow Running Scripts`. Search for **Run AppleScript** and insert it after a list-producing action.

2. Keep the supplied `on run {input, parameters}` and `end run` lines. Bind the action’s input token to the list to process.

3. Inside the handler use `count of input` for the length. Guard `item 1 of input` with a positive count before reading the first item.

![Input — A, B, C → AppleScript — count of input → Dictionary — {total: 3}](./assets/diagram.svg)

4. Replace the return line with `return {total:(count of input)}`. The record becomes a dictionary. Add **Get Dictionary Value** and enter `total`.

5. A `tell application` block can trigger a separate macOS prompt. Review app-specific control under `System Settings > Privacy & Security > Automation`.
