---
name: premiere-pro-dialogue-submix-eq
title: "Route two voices through a shared EQ submix"
description: "Route two mics through one bus, shape speech with a high-pass and bell cut, and ride a phrase with Touch automation."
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
---

# Route two voices through a shared EQ submix

A1 and A2 carry voices recorded in the same room. A3 carries music that should bypass dialogue EQ.

1. Choose **Sequence > Add Tracks** and add one stereo audio submix. Press **Shift+6** for **Audio Track Mixer**. Rename the submix DX.
2. Set A1 and A2 **output** to DX. Route DX and A3 to **Mix**. Pull down DX briefly. Both voices should drop out together with music still audible.

![Two mics share one EQ](./assets/bus.svg)

3. Expand **Show/Hide Effects and Sends**. In the first DX effect slot choose **Filter and EQ > Parametric Equalizer** and double-click its name.
4. Try **HP 75 Hz, 12 dB/oct** for rumble. For room mud start a bell at **250 Hz, −2 dB, Q 1.4**. If only A2 sounds boxy, put the bell on A2 instead.
5. For one quiet line switch A1 to **Touch**, play and raise its fader 2 dB. Release to return to the previous curve, stop and switch to **Read** for playback.

![High-pass and a shallow bell cut](./assets/eq.svg)
