---
name: davinci-resolve-fairlight-mix-minus
title: "Deliver a stereo mix and a dialogue-free M&E track"
description: "Route dialogue around a music-and-effects bus and map both stereo versions into one master."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Fairlight, FlexBus, M&E, mix minus, multitrack export]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Fairlight Audio Post"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fairlight-Audio-Post.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Editor’s Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 171 · Busses and Patching"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Deliver a stereo mix and a dialogue-free M&E track

For dubbing, keep dialogue and its reverb out of the music-and-effects mix. Restore missing footsteps or room tone from separate effects tracks.

1. In a FlexBus project open `Fairlight > Bus Format`. Name the stereo main **FULL**. Click `Add Bus` twice. Name both stereo busses **DX** and **ME**.
2. In `Mixer > Bus Outputs` click **+** on speech tracks and choose DX. Send music and effects tracks to ME. Click the right edge of each original FULL assignment and choose `Remove Bus Output` so no track feeds FULL twice.
3. On DX and ME add FULL as their output. In `Control Room` monitor ME alone through a dialogue scene, then switch back to FULL. Move any audible dialogue returns to DX.

![DX and ME each reach FULL once, with no dialogue path to ME](./assets/bus.svg)

4. On `Deliver` (**Shift+8**) choose `Single clip`, **QuickTime** and a compatible video codec. Under `Audio` select `Linear PCM`, **24-bit**. Set `Output Track 1` to **FULL (Stereo)**.
5. Click **+** beside Output Track 1. Choose **ME (Stereo)** on track 2. Keep `Render one track per channel` off to retain two stereo pairs. Add to the render queue.

![Two separate stereo pairs in the QuickTime master](./assets/tracks.svg)
