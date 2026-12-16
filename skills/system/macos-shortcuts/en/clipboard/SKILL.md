---
name: macos-shortcuts-clipboard
title: "Clipboard input, Local Only and expiration"
description: "Read the current clipboard once and control the lifetime of a new copy."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Get Clipboard", "Copy to Clipboard", "Local Only", "Expiration"]
sources:
  - title: "Variable types · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/variable-types-apdd2b316022/7.0/mac/26"
  - title: "Limit the input for a shortcut · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/limit-the-input-for-a-shortcut-apd8195f96d6/7.0/mac/26"
  - title: "Shortcut completion · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/shortcut-completion-apda9578f70f/7.0/mac/26"
---

# Clipboard input, Local Only and expiration

Read the current clipboard once and control the lifetime of a new copy.

1. Search for **Get Clipboard** and place it where the current content should be read. Reuse its output token for a snapshot of that value.

2. For fallback only, choose `If there’s no input > Get Clipboard` in the receive action. A supplied selection takes precedence.

3. Add **Copy to Clipboard** and select the object to publish. Passing an image token directly preserves the image for pasting.

![Get Clipboard — Current value → Copy to Clipboard — Local Only → Expiration — Date + 5 min](./assets/diagram.svg)

4. Expand the card and enable **Local Only** to keep this copy off Universal Clipboard on nearby devices.

5. For **Expiration**, insert a future date from **Adjust Date**, such as **Current Date** plus five minutes. Bind the copy input back to the content, since the preceding result is a date.
