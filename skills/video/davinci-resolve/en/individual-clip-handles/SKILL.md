---
name: davinci-resolve-individual-clip-handles
title: "Individual Clips export with frame handles and unique filenames"
description: "Render repeated uses of one source as distinct files with extra frames for editorial revisions."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Individual Clips, frame handles, dailies, DNxHR, filenames]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 187 · Rendering Media"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Individual Clips export with frame handles and unique filenames

**Individual clips** creates a file per timeline event. At normal speed, output length equals used frames plus available head and tail handles, limited by the source boundaries.

1. Place the selects on a dedicated timeline. Open `Deliver` (**Shift+8**) → `Custom Export > Individual clips`. Set `Entire Timeline` and choose **QuickTime / DNxHR HQX** for high-bit-depth editorial exchange.
2. Under `Video > Advanced Settings` set `Add … frame handles` to **12**. At 24 fps that gives half a second on each end where source frames exist. A 48-frame normal-speed cut with both handles yields **72 frames**.

![Twelve frames on each side of a 48-frame selection](./assets/handles.svg)

3. For one use per unique source choose `File > Filename uses > Source name`. For repeated ranges choose `Custom name`, enter a common base name, enable `Use unique filenames` and choose `Suffix`.
4. For silent VFX pulls turn off `Export Audio`. For sync dailies keep linked production audio with `Linear PCM`. Save the recipe from the Render Settings menu → `Save as New Preset` and add the job to the queue.

![Two ranges from the same source get different suffixes](./assets/names.svg)
