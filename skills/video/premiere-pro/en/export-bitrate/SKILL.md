---
name: premiere-pro-export-bitrate
title: "H.264 and HEVC Export: Bitrate, Passes and Keyframe Distance"
description: "Estimate file size, choose rate control and distinguish hardware encoding from render quality settings."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["H.264", "HEVC", "VBR", "CBR", "bitrate"]
sources:
  - title: "Export settings reference in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/overview-of-export-settings.html"
  - title: "Video encoding settings reference for Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/video-encoding-settings.html"
  - title: "Basic video export settings in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/basic-video-settings.html"
---

# H.264 and HEVC Export: Bitrate, Passes and Keyframe Distance

Target bitrate budgets data over time. Frame size, frame rate and motion determine how much detail that budget can preserve.

1. Press **Cmd+M** (Windows **Ctrl+M**). In **Media File > Format** choose H.264 or HEVC. Open **Video > More**. **Match Source** takes supported dimensions and frame rate from the sequence.

2. Under **Encoding Settings > Performance**, **Hardware Encoding** uses the available encoder. Switch to **Software Encoding** when a required profile or pass option is unavailable.

3. In **Bitrate Settings** choose **CBR** for a steady rate or **VBR** for scene-dependent allocation. **VBR, 2 pass** analyzes complexity before encoding and takes longer than one pass.

![Rate control across varying complexity](./assets/controls.svg)

4. Approximate MB = (target video Mbps + audio kbps ÷ 1000) × seconds ÷ 8. **Maximum Bitrate** caps bursts. Container overhead and VBR make actual size vary.

5. **Key Frame Distance** is in frames. Multiply fps by the desired interval in seconds. **Use Maximum Render Quality** targets scaling quality and **Render at Maximum Depth** targets processing precision.
