---
name: davinci-resolve-adr-cues-recording
title: "Fairlight ADR cue lists, guide routing and layered takes"
description: "Define cue boundaries, route a recording input and countdown, then record and audition alternate takes."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["ADR", "Record Source", "Guide Track", "cue", "takes"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3763–3771"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3763"
---

# Fairlight ADR cue lists, guide routing and layered takes

ADR uses a timecoded cue list to repeat the same record range. Pre-roll gives context before the In point. Post-roll continues playback after Out.

1. On Fairlight (**Shift+7**), open `ADR > Setup`. Choose `Record Track` first to unlock `Record Source`, then select the microphone input. Assign the original recording to `Guide Track`.

2. Start with **3 s** Pre Roll. For `Beep to In Point` open `Fairlight > Patch Input/Output`, route `System Generator > Beeps` to the monitor audio outputs and click Patch.

3. Set **I** and **O** on the timeline. In `ADR > List` click `New Cue`. Enter the dialogue and character. Changing the cue timecodes changes the repeat range.

![Repeated takes share the recording interval between pre-roll and post-roll](./assets/diagram.svg)

4. In `Record` select the cue and use `Rehearse` for timing. Click `Record` for a pass with enabled prompts. Recording another take adds a layer over the same range.

5. Select a take in the Take list and click `Play`. Rate alternatives with stars. If the original masks playback, mute the guide during review.
