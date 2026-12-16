---
name: audition-sidechain
title: "Sidechain sends and compressor detection"
description: "Use a separate track as a compressor key while preserving both audible output paths."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Sidechain", "Dynamics Processing", "Sends", "Ducking"]
sources:
  - title: "Routing and EQ controls in a multitrack session | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
  - title: "Apply amplitude and compression effects to audio | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/amplitude-compression-effects.html"
  - title: "Applying effects while working on multitrack sessions | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
  - title: "Adobe Audition CC Help and Tutorials (2015)"
    url: "https://helpx.adobe.com/archive/en/audition/cc/2015/audition_reference.pdf"
---

# Sidechain sends and compressor detection

The key signal drives the detector. Gain reduction happens on the track hosting the compressor.

1. Select the track to attenuate. In `Window > Effects Rack > Track Effects` insert `Amplitude and Compression > Dynamics Processing` or a compressor that exposes a sidechain input.

2. In the effect window enable **Side-Chain** and choose the available mono or stereo input for the key. For Dynamics Processing set a compression segment above the threshold. A straight unity line cannot duck.

![Key track · Send a copy · Sidechain input · Detector controls gain · Target track · Attenuated output](./assets/diagram.svg)

3. On the trigger track open **Mixer > Sends**, enable a send and choose the sidechain destination identified by the target track and effect. Keep both track outputs routed to Mix.

4. Choose **Pre-Fader** for independent triggering or **Post-Fader** to follow the key fader. Raise send level or lower threshold until trigger events register on **Gain Reduction**.

5. Shorter attack catches onsets. Increase release to bridge gaps between syllables. Toggle send power to compare detector action without muting the key’s main output.
