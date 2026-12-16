---
name: wps-office-writer-wildcards
title: "Wildcard searches and format-only replacement"
description: "Match variable text and assign independent formatting to find and replacement fields."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "Use wildcards", "One character", "Variable", "Format"]
sources:
  - title: "Guide to Using the Find, Replace, and Go To Features in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063649043730434-guide-to-using-the-find-replace-and-go-to-features-in-wps-docs-for-mac"
  - title: "WPS Docs Find, Replace, and Locate Feature User Guide"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742029543723010-wps-docs-find-replace-and-locate-feature-user-guide"
---

# Wildcard searches and format-only replacement

Open `Home > Find and Replace > Replace` in Writer. Expand **Advanced Search** and enable **Use wildcards**. On Mac use the ribbon if macOS intercepts `⌘H` (Windows `Ctrl+H`).

1. In **Find what**, use **Special** to insert a pattern. Use `^#` for a digit or `?` for any single character. `A?B` matches A7B but skips A27B.

2. Use `*` for a variable number of characters. Add literal text on both sides and step through matches to see how far each extends.

![One character · Variable · Format](./assets/writer-wildcards.svg)

3. For formatting alone turn wildcards off and clear both text boxes. With the cursor in **Find what**, choose **Format** and set the source attribute, for example italic.

4. Click **Replace with** and use **Format** again to set the target attribute. Replace one occurrence before **Replace All**. Clear both formatting conditions before a new text search.
