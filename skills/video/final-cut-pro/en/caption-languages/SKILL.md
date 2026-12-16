---
name: final-cut-pro-caption-languages
title: "Caption roles, language copies and format validation"
description: "Keep translations aligned and create separate deliverables by caption format."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Closed Captions", "caption roles", "iTT", "CEA-608"]
sources:
  - title: "Apple · Create closed captions"
    url: "https://support.apple.com/guide/final-cut-pro/create-closed-captions-vere399dab5e/mac"
  - title: "Apple · Create multilingual closed captions"
    url: "https://support.apple.com/guide/final-cut-pro/create-multilingual-closed-captions-verac5c93e0f/mac"
  - title: "Apple · Convert closed captions to another format"
    url: "https://support.apple.com/guide/final-cut-pro/convert-closed-captions-to-another-format-ver243c646c5/mac"
  - title: "Apple · Adjust and arrange closed captions"
    url: "https://support.apple.com/guide/final-cut-pro/adjust-and-arrange-closed-captions-verf8d5b6e49/mac"
  - title: "Apple · Final Cut Pro 11.2 · Create multilingual captions"
    url: "https://support.apple.com/guide/final-cut-pro/create-multilingual-captions-verac5c93e0f/11.2/mac/15.6"
  - title: "Apple · Keyboard shortcuts"
    url: "https://support.apple.com/guide/final-cut-pro/keyboard-shortcuts-ver90ba5929/mac"
---

# Caption roles, language copies and format validation

A caption role identifies the format. Its subroles hold language versions with independent text.

1. Choose `Modify > Edit Roles` and add a caption role for SRT, iTT or CEA-608. Add languages to the role, then click Apply.

2. Press **⌥C** at the playhead to add a caption. With the editor already open use **⌃⌥C**. Select a multiline caption and press **⌃⌥⌘C** to turn each line into a separate, consecutive caption.

![Aligned subroles · English / Chinese / Same timing](./assets/diagram.svg)

3. Select one caption and press **⌘A** once for its language. Choose `Edit > Closed Captions > Duplicate Captions to New Language` (in 11, under `Edit > Captions`). Replace the copied text while retaining timing.

4. For a format variant use `Duplicate Captions to New Format`. Inspect red items in the Captions index. Correct overlapping times, unsupported characters or line limits for that format.
