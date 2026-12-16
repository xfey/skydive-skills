---
name: audition-plugin-manager
title: "Audio Plug-in Manager scanning and effect layouts"
description: "Scan supported formats, reload an updated effect and request a compatible channel layout."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Audio Plug-in Manager", "VST3", "VST", "Audio Units"]
sources:
  - title: "How to Add third-party plug-ins for Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/adding-third-party-plug-ins.html"
  - title: "Editing multichannels files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/importing-recording-and-playing/multichannel-audio-workflow.html"
  - title: "Using effects control in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/effects-controls.html"
---

# Audio Plug-in Manager scanning and effect layouts

Both systems support VST and VST3. Audio Units are available on macOS. Search paths and effect channel layouts are configured separately.

1. Close the session using the effects and choose `Effects > Audio Plug-in Manager`.

2. Under **VST Plug-in Folders**, use **Add** for legacy VST folders or **Default** for the standard path. VST3 uses its own standard locations.

![VST folders · Legacy paths only · Scan · Enable valid effects · Effects Rack · Choose channel layout](./assets/diagram.svg)

3. In **Available Plug-ins** click **Scan for Plug-ins**. Select **Rescan Existing Plug-ins** after updating a processor. For **Not Working** select **Reload**.

4. Toggle **Enable** to control menu visibility and confirm with **OK**. Reopen the session and insert the effect in an Effects Rack slot.

5. Use the effect window’s **Channel Map Editor** to request a supported input layout. A stereo processor can address just a pair of channels in multichannel material.
