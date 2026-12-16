---
name: davinci-resolve-proxy-smart-cache
title: "Proxy Media, Smart Render Cache and original-media delivery"
description: "Decode lighter media while editing, cache heavy grades and return to camera originals for finishing."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Proxy Media, Smart Cache, DNxHR, playback]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Editor’s Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 8 · Proxies and Render Cache"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Casey Faris · Editing with proxies"
    url: "https://www.youtube.com/watch?v=WjVmiGEmD14"
---

# Proxy Media, Smart Render Cache and original-media delivery

Proxies accelerate source decoding across timelines. Render Cache stores the result of image processing at a particular point in the edit.

1. Press **Shift+9** → `Master Settings > Optimized Media and Render Cache`. For UHD set `Proxy media resolution > Quarter` and `Proxy media format > DNxHR LB`. Under `Working Folders` choose fast storage for proxy generation and cache.
2. Right-click selected `Media Pool` clips → `Generate Proxy Media`. Choose `Playback > Proxy Handling > Prefer Proxies`. The `Proxy` column in list view should show **960 × 540** for 3840 × 2160 sources.

![The same quarter-resolution file serves two timelines](./assets/decode.svg)

3. For detailed keys switch to `Disable All Proxies`. Choose `Playback > Render Cache > Smart` for heavy effects. Play or idle while red bars turn blue. Edits upstream of a cache point can turn its bar red again.
4. If a slow clip has no bar, right-click it → `Render Cache Color Output`. For a full-quality review set `Render Cache > None` and turn off `Use Optimized Media if Available`.
5. On `Deliver` leave `Use proxy media`, `Use optimized media` and `Use render cached images` unchecked for an original-media render. Clear obsolete cache via `Playback > Delete Render Cache > Unused`.

![Only the modified span needs to rebuild its cached frames](./assets/cache.svg)
