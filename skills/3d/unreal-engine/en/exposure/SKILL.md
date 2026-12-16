---
name: unreal-engine-exposure
title: "Manual EV100 and automatic exposure metering"
description: "Lock brightness or bound adaptation to measured scene luminance."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Auto Exposure", "EV100", "Metering Mode"]
sources:
  - title: "Epic Games · Auto Exposure in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/auto-exposure-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Post Process Effects in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.6"
---

# Manual EV100 and automatic exposure metering

**Post Process Volume → Details → Exposure → Metering Mode**

Lock brightness or bound adaptation to measured scene luminance.

- Enable the override and choose **Auto Exposure Histogram** for percentile-based metering or **Basic** for average log luminance.

- Set **Min EV100 / Max EV100** in extended-range projects, otherwise Min/Max Brightness. Equal limits disable adaptation. Speed Up and Speed Down control transition rates.

- In **Manual** enable Apply Physical Camera Exposure to use aperture N, shutter time t in seconds and ISO. EV100 = log₂(N² × 100 ÷ (t × ISO)).

![Histogram / Meter · Limits / Clamp EV · Manual / Camera](./assets/controls.svg)

- With physical exposure off, manual EV100 defaults to 0. Increasing **Exposure Compensation** by one stop doubles linear exposure.

- Enable viewport **Game Settings** to respect scene exposure. Use **Show → Visualize → HDR (Eye Adaptation)** to compare target and actual EV100.
