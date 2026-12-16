---
name: davinci-resolve-camera-raw-decode
title: "Camera RAW decode overrides and BRAW sidecar metadata"
description: "Set project defaults, override white balance and exposure per clip, and distinguish grade data from a portable sidecar."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Camera RAW", "BRAW", "Decode Using", "sidecar"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3052–3057"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3052"
---

# Camera RAW decode overrides and BRAW sidecar metadata

RAW decoding precedes the Color node graph. The camera format determines which controls are available. A rendered video file no longer exposes sensor decoding.

1. Press **Shift+9** → `Camera RAW`. Choose the matching RAW profile. Set the project decode preference for that format, including camera metadata where supported.

2. On Color (**Shift+6**) select a RAW clip and open `Camera Raw > Decode Using > Clip`. This overrides the project for the selected source. Choose Project to inherit the shared defaults again.

3. With BRAW use custom white balance for Temperature and Tint. Exposure is relative to stops. Adjust these before building secondaries that depend on the decoded colors.

![BRAW metadata feeds the decoder before the grading nodes](./assets/diagram.svg)

4. A matching **.sidecar** beside a **.braw** file can override embedded look metadata. Keep the pair together when transferring those settings.

5. `Update Sidecar` writes the decode settings outside the project. It can replace existing sidecar metadata and does not serialize the Color node graph.
