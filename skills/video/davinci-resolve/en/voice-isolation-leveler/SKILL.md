---
name: davinci-resolve-voice-isolation-leveler
title: "Voice Isolation and Dialogue Leveler controls"
description: "Separate speech from background sounds and balance loud and quiet phrases at clip or track level."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Voice Isolation", "Dialogue Leveler", "Fairlight", "dialogue"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 974–976, 3938–3942"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=974"
---

# Voice Isolation and Dialogue Leveler controls

**Voice Isolation** (Studio) changes the ratio of voice to other sounds. **Dialogue Leveler** rides speech gain over time. Both use recorded material.

1. On Fairlight (**Shift+7**), select an audio clip → `Inspector > Audio`. For one setting across the track use the Mixer channel’s track FX controls. Avoid applying the same processor at both levels.

2. Enable `Voice Isolation` on mono, stereo or dual mono. Raise `Amount` toward **100%** to favor the isolated voice. Reduce it if consonants break up or room tone disappears abruptly.

3. Open `Dialogue Leveler`. Choose a preset that matches the recording level. `Reduce Loud Dialogue` rides down loud passages and `Lift Soft Dialogue` raises quiet ones.

![Isolation changes voice balance while leveling adjusts loud and quiet passages](./assets/diagram.svg)

4. Use `Background Reduction` for gentle suppression around speech. If pauses surge, compare with Lift Soft Dialogue off before increasing suppression.

5. Match the processed level with `Output Gain` for a bypass comparison. The track plugin shows a processing trace that the clip Inspector omits.
