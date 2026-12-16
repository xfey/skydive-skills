---
name: logic-pro-channel-eq
title: "Channel EQ bands, analyzer and mid-side processing"
description: "Shape bell and cut filters, compare pre/post spectra and restrict EQ to stereo components."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Channel EQ", "Analyzer", "Mid Side", "Q"]
sources:
  - title: "Apple · Logic Pro · Channel EQ parameters"
    url: "https://support.apple.com/guide/logicpro/channel-eq-parameters-lgcef1edc1d7/mac"
  - title: "Apple · Logic Pro · Use the Channel EQ Analyzer"
    url: "https://support.apple.com/guide/logicpro/use-the-channel-eq-analyzer-lgcef1edccd9/mac"
---

# Channel EQ bands, analyzer and mid-side processing

Channel EQ combines eight bands into one response. The analyzer shows signal energy independently of the filter curve.

1. Press **X** and click an empty channel EQ display, or insert `Audio FX > EQ > Channel EQ`. Enable a band with its icon above the graph.

2. Drag a bell point horizontally for frequency and vertically for gain. Increase `Q` to narrow the adjustment. Lower Q spreads it across neighboring frequencies.

3. The two outer cut filters use slope in dB/octave. A 24 dB/octave slope removes distant frequencies faster than 12 dB/octave. Shelves retain a level plateau.

![Filter curves and bandwidth](./assets/diagram.svg)

4. Switch `Analyzer` between Pre and Post to see the input and filtered spectra. Use the output Gain control to compensate for broad boosts or cuts.

5. On a stereo instance use `Processing > Mid Only` for the sum component or `Side Only` for the difference. A side-only low cut leaves centered bass intact.
