---
name: final-cut-pro-split-edits
title: "J and L cuts with expanded audio"
description: "Offset sound edits from picture edits while retaining the clip relationship."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Expand Audio", "split edit", "Detach Audio"]
sources:
  - title: "Apple · Create split edits"
    url: "https://support.apple.com/guide/final-cut-pro/create-split-edits-ver1632d82c/mac"
  - title: "Apple · Multichannel audio editing examples"
    url: "https://support.apple.com/guide/final-cut-pro/multichannel-audio-editing-examples-verdcd16ec/mac"
  - title: "Apple · Keyboard shortcuts"
    url: "https://support.apple.com/guide/final-cut-pro/keyboard-shortcuts-ver90ba5929/mac"
---

# J and L cuts with expanded audio

Expanded audio allows independent edge trims. Detached audio becomes a separate connected clip.

1. Select adjacent clips and choose `Clip > Expand Audio` (**⌃S**). Picture stays above its extended waveform.

2. For a J cut drag the incoming audio start left so the next sound leads the picture. For an L cut extend the outgoing audio end past the picture cut.

![Sound leads or trails picture · J cut / L cut / Picture cut](./assets/diagram.svg)

3. Use **⇧[** or **⇧]** for a single audio edge and `⇧\` for both. Nudge with **,** or **.**. The corresponding **⌃** combinations select video edges.

4. Press **⌃S** again to collapse while keeping the offset. Use `Trim > Align Audio to Video` to undo the split. **⌃⇧S** detaches the audio instead.
