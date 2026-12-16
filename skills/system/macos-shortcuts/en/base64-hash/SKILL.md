---
name: macos-shortcuts-base64-hash
title: "Base64 encoding, decoding and file hashes"
description: "Keep the original bytes distinct from their text representation when calculating a digest."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Base64 Encode", "Decode", "Hash", "SHA-256"]
sources:
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Adjust variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/adjust-variables-apda36b9018b/7.0/mac/26"
  - title: "Navigate the action list · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/navigate-the-action-list-apdc33e4f4da/7.0/mac/26"
---

# Base64 encoding, decoding and file hashes

Keep the original bytes distinct from their text representation when calculating a digest.

1. Search for **Base64 Encode**. Choose a file token to encode its bytes or a text token for the string itself.

2. Expand the card and set **Line Breaks** to **None** for a single JSON field. The three letters `abc` encode as `YWJj`.

3. Switch the action to **Decode** to recover the data. Strip a prefix such as `data:image/png;base64,` before decoding a data URL.

![Base64 Encode — abc → YWJj · Decode — YWJj → abc · SHA-256 — ba7816bf…](./assets/diagram.svg)

4. For a checksum search for **Hash**, select **SHA-256** and point it at the original file or decoded bytes. The Base64 string has a different digest.

5. Use **If** to compare the resulting hex text with a reference in the same letter case. Even a trailing newline changes the digest.
