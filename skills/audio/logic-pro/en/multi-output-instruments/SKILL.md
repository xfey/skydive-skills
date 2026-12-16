---
name: logic-pro-multi-output-instruments
title: "Multi-output instruments and mixer returns"
description: "Expose secondary plug-in outputs as aux strips for separate processing, automation and export."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Multi Output", "Aux", "Instrument"]
sources:
  - title: "Apple · Logic Pro · Use multi-output instruments"
    url: "https://support.apple.com/guide/logicpro/use-multi-output-instruments-lgcp8e887f45/mac"
  - title: "Apple · Logic Pro · Use multi-output instruments"
    url: "https://support.apple.com/guide/logicpro/use-multi-output-instruments-lgcp4ff5d47e/mac"
---

# Multi-output instruments and mixer returns

One instrument can generate several audio streams from a single MIDI part. Its first pair stays on the instrument strip.

1. Click the Instrument slot and select the plug-in’s `Multi Output` configuration. The stereo instance exposes only its main pair.

2. In the instrument’s own mixer or output assignments, send separate sounds to 3–4, 5–6 and subsequent outputs. Leave the main sounds on 1–2.

3. Press **X**. Click **+** at the bottom of the instrument strip once per additional return. Logic assigns successive plug-in outputs to new aux inputs.

![Instrument output pairs](./assets/diagram.svg)

4. Name the aux strips and insert effects separately. An empty return usually means no kit piece or zone has been assigned to that plug-in output.

5. Select the returns and choose `Options > Create Tracks for Selected Channel Strips` to expose their own automation lanes and track export entries.
