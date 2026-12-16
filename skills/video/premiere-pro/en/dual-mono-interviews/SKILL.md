---
name: premiere-pro-dual-mono-interviews
title: "Audio Channels: Stereo, Dual Mono and Source Mapping"
description: "Assign source channels to separate mono clips or a single stereo pair before editing."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["audio channels", "dual mono", "channel mapping", "stereo"]
sources:
  - title: "Change source audio channel mapping in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/advanced-audio-techniques/change-source-audio-channel-mapping.html"
  - title: "Map source audio channels on import in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/advanced-audio-techniques/map-source-audio-channels-on-import.html"
  - title: "Premiere keyboard shortcuts | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Audio Channels: Stereo, Dual Mono and Source Mapping

**Clip Channel Format** determines how Premiere exposes recorded channels for editing. Configure it on the original media before attaching proxies.

1. In **Project** select recordings with the same wiring. Press **Shift+G** for **Clip > Modify > Audio Channels**. Audition each source column with **Playback**.

2. Choose **Stereo** and one clip to preserve an L/R pair. For independent inputs set **Clip Channel Format > Mono** and **Number of Audio Clips > 2**.

![Map each input exactly once](./assets/mapping.svg)

3. In the matrix map clip 1 only to L and clip 2 only to R. For a single usable channel choose one mono clip and map only that column. Click **OK**.

4. Load the modified source again and patch its two audio components to A1 and A2. Insert a fresh excerpt. Earlier timeline edits may still use the old mapping.

5. Open **Audio Track Mixer** (**Shift+6**). Solo each track to identify the inputs. Use the two mono pan controls for independent placement and the faders for independent levels.

![Independent level changes after mapping](./assets/levels.svg)
