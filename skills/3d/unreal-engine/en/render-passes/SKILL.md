---
name: unreal-engine-render-passes
title: "MRQ linear EXR, OCIO and Cryptomatte passes"
description: "Export scene-linear color and separable object IDs for compositing."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["EXR", "OCIO", "ACEScg", "Cryptomatte"]
sources:
  - title: "Epic Games · Cinematic Render Passes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-render-passes-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Cinematic Rendering Image Quality Settings in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-rendering-image-quality-settings-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Cinematic Render Settings and Formats in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-render-settings-and-formats-in-unreal-engine?application_version=5.6"
---

# MRQ linear EXR, OCIO and Cryptomatte passes

**Movie Render Queue → job Settings → + Setting → EXR Sequence [16bit]**

Export scene-linear color and separable object IDs for compositing.

- Keep Deferred Rendering for beauty. EXR stores half-float color. **Color Output → Disable Tone Curve** preserves linear values beyond 1 when exporting without an OCIO transform.

- For ACEScg enable OpenColorIO and configure **Color Output** with an OCIO Configuration asset. Match source to project working space and destination to ACEScg. EXR alone does not select ACEScg.

- Enable **Movie Render Queue Additional Render Passes** in Plugins and restart. Add **Object Ids (Limited)** and choose ID Type for actor or material grouping.

![OCIO / Color space · EXR / Layers · IDs / Matte groups](./assets/controls.svg)

- For matching mattes use **Disable Multisample Effects** on deferred passes, AA None, Temporal 1 and at least 8 spatial samples. Avoid color transforms on data passes.

- Enable EXR **Multilayer** to carry Cryptomatte layers. Read them with a Cryptomatte-aware compositor. Object IDs in this workflow require the editor.
