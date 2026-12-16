---
name: unreal-engine-light-shaping
title: "Rect Light shape, lighting channels and functions"
description: "Control emitter dimensions, receiver selection and projected intensity masks."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Rect Light", "Lighting Channels", "Light Function"]
sources:
  - title: "Epic Games · Rectangular Area Lights in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/rectangular-area-lights-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · Using Lighting Channels in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/using-lighting-channels-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Using Light Functions in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/using-light-functions-in-unreal-engine?application_version=5.6"
---

# Rect Light shape, lighting channels and functions

**Place Actors → Lights → Rect Light → Details**

Control emitter dimensions, receiver selection and projected intensity masks.

- Set **Source Width** along local Y and **Source Height** along local Z to shape reflections. **Attenuation Radius** limits reach. Physical shadow response varies with shadow method.

- Adjust **Barn Door Angle** and **Barn Door Length** to restrict lateral spill. Rotate the light to aim its emitting face.

- Under **Lighting Channels** set at least one shared channel on light and receiving primitive. Both default to channel 0. Clear 0 for exclusive channel 1 lighting.

![Rect / Dimensions · Channels / Intersection · Function / Mask](./assets/controls.svg)

- Channels primarily filter dynamic direct lighting on opaque geometry. Indirect bounce may still reach other surfaces.

- For a projected mask set Material Domain to **Light Function**, feed Emissive and assign **Light Function Material** on a supported non-static light. Adjust Light Function Scale and Fade Distance.
