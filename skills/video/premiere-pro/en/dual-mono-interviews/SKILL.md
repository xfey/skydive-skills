---
name: premiere-pro-dual-mono-interviews
title: "Split a stereo interview recording into two mono mics"
description: "Map each source channel to a separate mono clip so two voices can be centered and mixed independently."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["dual mono", "audio channels", "channel mapping", "lavalier"]
sources:
  - title: "Change source audio channel mapping in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/advanced-audio-techniques/change-source-audio-channel-mapping.html"
  - title: "Map source audio channels on import in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/advanced-audio-techniques/map-source-audio-channels-on-import.html"
  - title: "Premiere keyboard shortcuts | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Split a stereo interview recording into two mono mics

A recorder put the host on L and the guest on R. Configure the source before editing, using the original media with no proxies attached.

1. In **Project** select recordings with the same wiring. Press **Shift+G** for **Clip > Modify > Audio Channels**. Audition each source column with **Playback**.
2. Set **Clip Channel Format** to **Mono** and **Number of Audio Clips** to **2**. Clear any duplicate checks in the mapping grid.

![Map each input exactly once](./assets/mapping.svg)

3. Map clip 1 to source L only and clip 2 to R only. Click **OK**. For a single lav with silence on R, use just one mono clip mapped to L.
4. Load the modified source again and patch its two audio components to A1 and A2. Insert a fresh excerpt. Earlier timeline edits may still use the old mapping.
5. Open **Audio Track Mixer** with **Shift+6**, center both pans and solo each track. Lower the idle microphone during the other person’s lines to reduce room bleed.

![Lower the idle microphone](./assets/levels.svg)
