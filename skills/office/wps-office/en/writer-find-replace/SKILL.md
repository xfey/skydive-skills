---
name: wps-office-writer-find-replace
title: "Find, replace and jump by element"
description: "Control match scope, paragraph tokens and navigation targets."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "Find and Replace", "Match width", "Replace", "Go To"]
sources:
  - title: "WPS Docs Find, Replace, and Locate Feature User Guide"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742029543723010-wps-docs-find-replace-and-locate-feature-user-guide"
  - title: "Guide to Using the Find, Replace, and Go To Features in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063649043730434-guide-to-using-the-find-replace-and-go-to-features-in-wps-docs-for-mac"
---

# Find, replace and jump by element

Open `Home > Find and Replace > Find` in Writer or press `⌘F` (`Ctrl+F`). Use the full dialog for replacements and navigation by object.

1. Check case and full-width matching when visually similar Latin letters or digits are missed. Highlight all matches to see their distribution.

2. In **Replace**, a blank replacement deletes the match. Use `^p` for a paragraph boundary in ordinary search mode. Replacing it with a space joins adjacent paragraphs.

![Match width · Replace · Go To](./assets/writer-find-replace.svg)

3. Use **Find Next** and **Replace** to step through exceptions. With a selection active, decline a prompt to continue outside it if the scope should stay local.

4. In **Go To** (`⌘G` on Mac, `Ctrl+G` on Windows) choose the unit before entering a number. Section 3 and page 3 can point to different locations.
