---
name: word-formatting-diagnostics
title: "Formatting marks, Reveal Formatting and Style Inspector"
description: "Read nonprinting characters and distinguish style definitions from direct formatting on a selection."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Show/Hide", "Reveal Formatting", "Style Inspector", "Direct formatting"]
sources:
  - title: "Show or hide tab marks in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/show-or-hide-tab-marks-in-word"
  - title: "Keyboard shortcuts in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/word/keyboard-shortcuts-in-word"
  - title: "Understanding Styles in Microsoft Word - A Tutorial in the Intermediate Users Guide to Microsoft Word"
    url: "https://www.addbalance.com/usersguide/styles.htm"
---

# Formatting marks, Reveal Formatting and Style Inspector

**Home > ¶** exposes document structure. A style name alone cannot account for manual overrides.

1. Press `⌘8` (`Ctrl+Shift+8`). A dot is a space, an arrow is a tab, ↵ is a manual line break and ¶ ends a paragraph with its own formatting.

2. For persistent marks use `Word > Settings > View` (Windows `File > Options > Display`). Individually enabled marks stay visible when ¶ is off.

![Reading the marks in a paragraph](./assets/formatting-diagnostics.svg)

3. On Windows press `Shift+F1` for **Reveal Formatting**. Enable **Distinguish style source** or **Compare to another selection**, then click the second sample to isolate differences.

4. Windows `Home > Styles > Style Inspector` separates paragraph and text-level overrides. Mac lacks these two inspection panes. Use **Styles Pane** and compare `Format > Font` and `Format > Paragraph` with **Modify Style**.
