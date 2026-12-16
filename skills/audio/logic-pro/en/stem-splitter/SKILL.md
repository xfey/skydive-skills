---
name: logic-pro-stem-splitter
title: "Stem Splitter extraction and custom submixes"
description: "Separate one mixed recording into editable audio regions and combine remaining parts in a submix."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Stem Splitter", "Submix", "Summing Stack"]
sources:
  - title: "Apple · Logic Pro · Extract vocal and instrumental stems with Stem Splitter"
    url: "https://support.apple.com/guide/logicpro/extract-vocal-instrumental-stems-stem-lgcp61bae908/mac"
  - title: "Apple · Logic Pro · What’s new in Logic Pro 13"
    url: "https://support.apple.com/guide/logicpro/whats-new-in-logic-pro-13-lgcp4a62a494/mac"
---

# Stem Splitter extraction and custom submixes

Stem Splitter analyzes one mono or stereo audio region on an Apple silicon Mac (M1 or later).

1. In Tracks, Control-click the audio region and choose `Processing > Stem Splitter`. A preset sets the initial combination.

2. Select the parts to extract individually. Logic Pro 11.2 added guitar and piano to vocals, drums, bass and other instruments.

3. Where available, leave two or more parts unchecked and enable `Submix` to combine them. Open its More menu to exclude an unwanted part from the mix.

![Selected parts and combined remainder](./assets/diagram.svg)

4. In Logic Pro 13, enable `Individual Kit Pieces` and select the kit parts to extract. This separates sounds inside the drum stem.

5. Click `Apply`. Logic mutes the original region and creates a summing stack below. Solo its subtracks for isolated edits, or mute the stack before unmuting the original.
