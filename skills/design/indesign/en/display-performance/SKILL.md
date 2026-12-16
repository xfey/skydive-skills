---
name: indesign-display-performance
title: "Display Performance and image resolution"
description: "Separate proxy rendering and object overrides from the effective resolution of placed images."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Display Performance", "High Quality Display", "Effective PPI"]
sources:
  - title: "Graphics appear pixelated, fuzzy, or grainy"
    url: "https://helpx.adobe.com/indesign/desktop/troubleshoot/file-and-output-issues/pixelated-graphics.html"
  - title: "Change transparency display settings"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/advanced-color-techniques/change-transparency-display-settings.html"
  - title: "Keyboard shortcuts"
    url: "https://helpx.adobe.com/indesign/using/default-keyboard-shortcuts.html"
---

# Display Performance and image resolution

A coarse screen preview can come from the display setting even when the linked original has enough pixels.

1. **View.** In `View > Display Performance`, Fast Display substitutes gray blocks, Typical Display uses proxies and High Quality Display renders more detail. `⌘⌥⇧Z` (`Ctrl+Alt+Shift+Z`) toggles fast and high quality.

2. **One frame.** Enable **Allow Object-Level Display Settings** in that submenu. Select a frame and choose `Object > Display Performance`. Use View Setting returns it to the document view.

![Typical Display · Proxy preview · High Quality Display · Same effective PPI](./assets/display-performance.svg)

3. **Defaults.** In `InDesign > Preferences > Display Performance` (Windows `Edit > Preferences`), set Default View and decide whether to preserve object-level choices. Adjust View Settings changes how each preset renders transparency and graphics.

4. **Source detail.** In `Window > Links`, expand Link Info. At uniform 200% scale a 300 ppi image has 150 effective ppi. Changing the view cannot restore those pixels.
