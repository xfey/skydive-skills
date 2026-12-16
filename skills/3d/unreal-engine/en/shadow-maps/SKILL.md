---
name: unreal-engine-shadow-maps
title: "Virtual Shadow Maps and directional cascades"
description: "Tune cached page reuse or distribute conventional shadow resolution over distance."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Virtual Shadow Maps", "CSM", "Shadow Map Method"]
sources:
  - title: "Epic Games · Virtual Shadow Maps in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-shadow-maps-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Rendering Settings in the Unreal Engine Project Settings"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/rendering-settings-in-the-unreal-engine-project-settings?application_version=5.6"
---

# Virtual Shadow Maps and directional cascades

**Project Settings → Engine → Rendering → Shadows → Shadow Map Method**

Tune cached page reuse or distribute conventional shadow resolution over distance.

- Choose **Virtual Shadow Maps** for fine Nanite detail. VSM renders requested pages and reuses valid pages across frames.

- Open **Lit → Virtual Shadow Map → Cached Page** where supported. Moving lights invalidate many pages. Moving casters invalidate pages intersecting their bounds.

- Adjust Directional Light **Source Angle** or local light **Source Radius** for penumbra size. Larger sources can expose sampling noise.

![VSM / Cached pages · CSM / Distance bands · Source angle / Softness](./assets/controls.svg)

- For conventional **Shadow Maps** select the Directional Light → Cascaded Shadow Maps. Set **Dynamic Shadow Distance** for its mobility and **Num Dynamic Shadow Cascades**.

- Increasing **Distribution Exponent** concentrates detail near the camera. **Transition Fraction** softens seams between cascades. These CSM settings do not distribute VSM pages.

- In Cached Page view, green indicates reuse, red marks uncached pages and blue indicates a cached static page with uncached dynamic content.
