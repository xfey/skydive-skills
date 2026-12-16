---
name: macos-shortcuts-encode-media
title: "Encode Media audio, video and speed settings"
description: "Extract an audio track or choose video size and playback speed before saving."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Encode Media", "Audio Only", "HEVC", "Speed"]
sources:
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Input types · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/input-types-apd7644168e1/7.0/mac/26"
  - title: "Share actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/share-actions-apdaf74d75a5/7.0/mac/26"
---

# Encode Media audio, video and speed settings

Extract an audio track or choose video size and playback speed before saving.

1. Search for **Encode Media**, select an audio or video file and expand the card. A share-sheet shortcut can accept **Media** in its receive action.

2. Enable **Audio Only** to extract sound. Choose **M4A** for compressed audio or **AIFF** for an uncompressed output where offered.

3. Disable **Audio Only** for video and open **Size**. Choose a resolution preset or an HEVC option when the receiving player supports it.

![Audio Only — M4A • AIFF · Video — HEVC preset · Speed — 2× → ½ duration](./assets/diagram.svg)

4. Set **Speed** to normal to keep timing or choose a faster or slower rate. At 2× a 60-second source plays in about 30 seconds.

5. Pass the encoded token to **Save File**. Changing a filename extension alone leaves the underlying video codec unchanged.
