---
name: davinci-resolve-dual-system-sync
title: "Sync recorder WAVs and isolate the lavalier channel"
description: "Keep reference audio through waveform synchronization and map only the desired mono channel into the edit."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [dual system, waveform sync, channel mapping, lavalier]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Editor’s Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Syncing Audio and Video"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Sync recorder WAVs and isolate the lavalier channel

Configure source clips before editing an interview. The example pairs camera stereo with a four-channel recorder WAV.

1. On `Media` (**Shift+2**) right-click the WAV → `Clip Attributes > Audio`. Note the source order, for example **Mix L, Mix R, Boom, Lav**. Listen to identify unnamed channels.
2. Select the matching camera clips and WAVs in `Media Pool`. Right-click → `Auto Sync Audio`. Choose `Synchronize using > Waveform` and enable `Retain embedded audio` plus `Retain video metadata`.

![Scratch and recorder waveforms align on a shared transient](./assets/wav.svg)

3. Check `Synced Audio` in list view. If one take fails, retry only that pair and set `Use channel number` to the track carrying the slate clearly.
4. Select just the synced videos with the same layout. In `Inspector > File > Audio Configuration` deselect the stereo pair and linked channels 3–5. Channel **6** now carries recorder input **4** alone.
5. Play a plosive in the source viewer. If a hollow double remains, check that neither camera scratch nor the recorder mix is still active alongside the lav.

![Two embedded and four linked channels leave one active mono mic](./assets/channels.svg)
