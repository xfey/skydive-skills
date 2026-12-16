---
name: final-cut-pro-caption-delivery
title: "Caption sidecars, start times and burn-in"
description: "Keep timecode references consistent when importing or exporting timed text."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["SRT", "sidecar", "closed captions", "burn-in"]
sources:
  - title: "Apple · Import closed captions"
    url: "https://support.apple.com/guide/final-cut-pro/import-closed-captions-ver4185ef95a/mac"
  - title: "Apple · Export closed captions"
    url: "https://support.apple.com/guide/final-cut-pro/export-closed-captions-ver245c7581b/mac"
  - title: "Apple · Share roles as files"
    url: "https://support.apple.com/guide/final-cut-pro/share-roles-as-files-verc9c84cdbc/mac"
  - title: "Apple · Final Cut Pro 11.2 · Import captions"
    url: "https://support.apple.com/guide/final-cut-pro/import-captions-ver4185ef95a/11.2/mac/15.6"
  - title: "Apple · Final Cut Pro 11.2 · Export captions"
    url: "https://support.apple.com/guide/final-cut-pro/export-captions-ver245c7581b/11.2/mac/15.6"
---

# Caption sidecars, start times and burn-in

Relative time subtracts the project start. Absolute time preserves program timecode.

1. In an open project choose `File > Import > Closed Captions` (11 uses `File > Import > Captions`). Set Import as Role to the format and language, then set the insertion time.

2. For text files alone choose `File > Export Closed Captions` (11 uses `File > Export Captions`). Select the desired language subroles under Roles.

![One caption five seconds after start · Project start / Relative / Absolute](./assets/diagram.svg)

3. With a project starting at 01:00:00, an item five seconds in exports at 00:00:05 using Relative to Timeline or 01:00:05 using Absolute.

4. For SRT clear Include Formatting if the receiver expects plain text. For a movie use `Export File > Roles > Captions` to burn in a language or embed supported CEA-608 data.
