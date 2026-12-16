---
name: logic-pro-sidechain-ducking
title: "Compressor sidechain ducking with a trigger bus"
description: "Route an external key signal to the detector and time gain reduction independently of the audible path."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Side Chain", "Ducking", "Compressor", "Bus"]
sources:
  - title: "Apple · Logic Pro · Compressor side chain parameters"
    url: "https://support.apple.com/guide/logicpro/compressor-side-chain-parameters-lgce0b2501de/mac"
  - title: "Apple · Logic Pro · Route audio via send effects"
    url: "https://support.apple.com/guide/logicpro/route-audio-via-send-effects-lgcp8ea0091c/mac"
  - title: "Why Logic Pro Rules · External and internal sidechaining"
    url: "https://whylogicprorules.com/external-vs-internal-sidechaining/"
---

# Compressor sidechain ducking with a trigger bus

The compressor sits on the signal to attenuate. The sidechain supplies the timing and level that trigger attenuation.

1. On the target channel insert `Audio FX > Dynamics > Compressor`. For one trigger choose its track in the plug-in header’s `Side Chain` menu.

2. To combine triggers, send each to one free bus and select that bus as Side Chain. Set the new aux return to `No Output` to avoid adding the triggers to the mix twice.

3. Use Pre Fader sends for a key independent of source faders. Open the compressor’s `Side Chain` panel, enable `Listen` to tune its filter and switch Listen off again.

![Audio path and detector input](./assets/diagram.svg)

4. Lower Threshold until triggers produce gain reduction. Increase Ratio for deeper attenuation. A shorter Attack catches more of the trigger onset.

5. Set Release for the recovery interval. At 120 BPM an eighth note lasts 250 ms, a timing reference for recovery between triggers.
