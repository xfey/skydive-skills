---
name: fl-studio-sampler-envelope
title: "Volume envelopes and cut groups"
description: "Shape note releases, limit overlapping bass notes and set one-way hi-hat choking."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Volume envelope", "Cut itself", "Cut groups", "808"]
sources:
  - title: "Image-Line · Sampler envelopes and LFOs"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_ins.htm"
  - title: "Image-Line · Miscellaneous channel settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_misc.htm"
---

# Volume envelopes and cut groups

1. In the Channel Rack (**F6**), click the Sampler and open `Envelope / instrument settings > Volume`. Enable the envelope to make note lengths govern playback.

2. ATT ramps up, HOLD maintains the peak, DEC falls to SUS. REL begins at note-off. For a tight gate start with zero attack, full sustain and short release.

3. Right-click the Channel button > `Cut itself`. In the wrench tab under `Cut groups` FL Studio assigns matching Cut and Cut by numbers to interrupt earlier steps.

![Volume → Hold → Release · Cut itself → Retrigger · Cut 1 → By 1 → One-way choke](./assets/diagram.svg)

4. For overlapping Piano Roll 808 notes, set wrench > `Polyphony > Max` to 1 or trim note ends. Step self-cutting has different behavior with scored notes.

5. Set a closed hat’s Cut to 1 and an open hat’s Cut by to 1. Leave the opposite fields blank for one-way choking. Use an unused number for another pair.

6. Cut sends note-off. Long envelope release can leave a tail even with correct group numbers. Shorten REL on the receiving instrument.
