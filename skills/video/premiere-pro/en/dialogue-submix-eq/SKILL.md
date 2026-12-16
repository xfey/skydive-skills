---
name: premiere-pro-dialogue-submix-eq
title: "Audio Track Mixer: Submix Routing, Parametric EQ and Touch"
description: "Route several tracks through one EQ and automate individual or group levels."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Audio Track Mixer", "submix", "Parametric Equalizer", "Touch", "automation"]
sources:
  - title: "Create submixes in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/advanced-audio-techniques/create-a-submix.html"
  - title: "Apply effects using Audio Track Mixer | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/apply-effects-using-audio-track-mixer.html"
  - title: "Apply audio effects in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/audio-effects-library.html"
  - title: "Audio Track Mixer automation modes in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/audio-track-mixer-automation-modes.html"
  - title: "Set audio effects as pre-fade or post-fade in Adobe Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/designate-a-track-effect-as-pre-fade-or-post-fade.html"
---

# Audio Track Mixer: Submix Routing, Parametric EQ and Touch

A submix sums its inputs before the Mix track. Its inserts process the combined signal and its fader controls the group.

1. Choose **Sequence > Add Tracks** and add one stereo audio submix. Press **Shift+6** for **Audio Track Mixer**. Rename the submix DX.

2. Set each contributing track’s **Output** to DX and route DX to **Mix**. Tracks routed straight to **Mix** bypass DX. A send can feed a parallel path while retaining the direct output.

![Two tracks through a bus and one direct output](./assets/bus.svg)

3. Expand **Show/Hide Effects and Sends**. In the first DX effect slot choose **Filter and EQ > Parametric Equalizer** and double-click its name. Right-click an insert and choose **Pre-Fader** to process before the fader or **Post-Fader** to feed it the automated level.

4. Set **HP** cutoff and slope to reduce rumble, for example **75 Hz** at **12 dB/oct**. For a bell, set center frequency, gain and **Q**. Higher Q narrows the affected band.

5. Select **Touch** on a track or submix. Move its fader during playback to write level changes. Release to return to existing automation. **Read** plays the curve without writing.

![High-pass and a shallow bell cut](./assets/eq.svg)
